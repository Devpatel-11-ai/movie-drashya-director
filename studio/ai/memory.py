from studio.models import Memory
class AgentMemoryService:
    def __init__(self, project, agent=None): self.project=project; self.agent=agent
    def remember(self,key,value,importance=5):
        m,_=Memory.objects.update_or_create(project=self.project,agent=self.agent,key=key,defaults={"value":value,"importance":importance}); return m
    def recall(self): return {m.key:m.value for m in Memory.objects.filter(project=self.project,agent=self.agent)}
