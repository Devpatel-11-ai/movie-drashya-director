from dataclasses import asdict
from studio.ai.llm import get_llm_provider
from studio.ai.prompts import AGENT_PROMPTS
from studio.ai.schemas import AgentOutput
from studio.ai.tools import budget_estimator, genre_mapper, rating_prediction
from studio.models import Agent, AgentRun
from studio.utils import estimate_tokens

class FilmAgentRunner:
    def __init__(self, project, slug: str):
        if slug not in AGENT_PROMPTS: raise ValueError(f"Unknown agent slug: {slug}")
        self.project=project; self.slug=slug; self.config=AGENT_PROMPTS[slug]
        provider=getattr(getattr(project.owner,"profile",None),"preferred_ai_provider",None)
        self.provider=get_llm_provider(provider)
    def run(self, context: dict) -> dict:
        agent,_=Agent.objects.get_or_create(slug=self.slug, defaults={"name":self.config["name"],"description":self.config["goal"],"goal":self.config["goal"],"system_prompt":self.config["prompt"],"output_schema":self.config.get("schema",{}),"tools":self.config.get("tools",[])})
        run=AgentRun.objects.create(project=self.project, agent=agent, input_payload=context)
        run.mark_running()
        genre=context.get("genre") or genre_mapper(self.project.idea)
        tool_notes={"genre":genre,"ratings":rating_prediction(self.project.idea),"budget":budget_estimator(genre)}
        prompt=f"Project: {self.project.title}\nIdea: {self.project.idea}\nContext: {context}\nTool Notes: {tool_notes}"
        response=self.provider.generate(prompt, system=self.config["prompt"])
        payload=asdict(AgentOutput(agent=self.config["name"],title=f'{self.config["name"]} Output',summary=response.text,details={"provider":response.provider,"tool_notes":tool_notes,"schema":self.config.get("schema",{})}))
        run.token_count=response.token_count+estimate_tokens(prompt); run.mark_success(payload)
        return payload
