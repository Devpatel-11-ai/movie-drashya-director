from studio.ai.agents import FilmAgentRunner
def run_agent_chain(project, slugs, initial_context):
    context=dict(initial_context); outputs=[]
    for slug in slugs:
        out=FilmAgentRunner(project,slug).run(context); outputs.append(out); context[slug]=out
    return {"outputs":outputs,"context":context}
