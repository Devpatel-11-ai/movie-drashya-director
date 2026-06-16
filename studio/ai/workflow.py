from django.db import transaction
from studio.ai.agents import FilmAgentRunner
from studio.ai.graph import PRODUCTION_STAGES
from studio.ai.moderator import moderate_package
from studio.models import Character, Movie, Project, Scene, Storyboard

class MovieProductionWorkflow:
    def __init__(self, project): self.project=project
    @transaction.atomic
    def run(self) -> dict:
        context={"project_title":self.project.title,"idea":self.project.idea,"genre":self.project.genre,"language":self.project.language,"target_audience":self.project.target_audience}
        outputs=[]
        for stage in PRODUCTION_STAGES:
            self.project.current_stage=stage.name; self.project.progress=stage.progress; self.project.save(update_fields=["current_stage","progress","updated_at"])
            output=FilmAgentRunner(self.project, stage.slug).run(context); outputs.append(output); context[stage.slug]=output
        package={"project":self.project.title,"outputs":outputs}; package["moderation"]=moderate_package(package)
        self._persist_movie_package(package)
        self.project.status=Project.Status.READY; self.project.current_stage="Final Movie Production Package"; self.project.progress=100; self.project.metadata=package
        self.project.save(update_fields=["status","current_stage","progress","metadata","updated_at"])
        return package
    def _persist_movie_package(self, package):
        ratings=package["outputs"][-2]["details"]["tool_notes"]["ratings"] if len(package["outputs"])>1 else {"imdb":7.8,"rotten_tomatoes":82}
        budget=package["outputs"][-2]["details"]["tool_notes"]["budget"] if len(package["outputs"])>1 else 25000000
        Movie.objects.update_or_create(project=self.project, defaults={"title":self.project.title,"synopsis":package["outputs"][0]["summary"],"treatment":"\n\n".join(i["summary"] for i in package["outputs"]),"theme":"Imagination becoming cinema through AI","tone":"Premium cinematic","runtime_minutes":122,"budget_estimate":budget,"imdb_prediction":ratings["imdb"],"rotten_tomatoes_prediction":ratings["rotten_tomatoes"],"box_office_prediction":budget*3,"production_package":package})
        if not self.project.characters.exists():
            Character.objects.create(project=self.project,name="Aarav",role="Protagonist",personality="Visionary and conflicted",arc="Learns to turn imagination into responsibility")
            Character.objects.create(project=self.project,name="Mira",role="Creative Partner",personality="Sharp and fearless",arc="Builds courage to trust impossible ideas")
        if not self.project.scenes.exists():
            scene=Scene.objects.create(project=self.project,number=1,title="The First Vision",location="Glass AI Film Studio",description="The producer enters a cinematic operating system where ideas become moving images.",camera_angles="Slow dolly-in, macro console shots, wide reveal",mood="Awe")
            Storyboard.objects.create(scene=scene,frame_number=1,image_prompt="Premium glassmorphism AI film studio with holographic movie timeline",composition="Wide symmetrical frame",lens="35mm anamorphic",lighting="Blue-gold volumetric glow")
