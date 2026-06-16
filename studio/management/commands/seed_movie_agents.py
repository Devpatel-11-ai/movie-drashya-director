from django.core.management.base import BaseCommand
from studio.ai.prompts import AGENT_PROMPTS
from studio.models import Agent

class Command(BaseCommand):
    help="Seed Movie Drashya Director AI agents."
    def handle(self,*args,**options):
        created=updated=0
        for slug,c in AGENT_PROMPTS.items():
            _,was_created=Agent.objects.update_or_create(slug=slug, defaults={"name":c["name"],"description":c["goal"],"goal":c["goal"],"system_prompt":c["prompt"],"output_schema":c.get("schema",{}),"tools":c.get("tools",[]),"is_active":True})
            created += int(was_created); updated += int(not was_created)
        self.stdout.write(self.style.SUCCESS(f"Seeded agents. Created: {created}, Updated: {updated}"))
