from dataclasses import dataclass, field
@dataclass(slots=True)
class AgentOutput:
    agent: str
    title: str
    summary: str
    details: dict = field(default_factory=dict)
    citations: list[str] = field(default_factory=list)
@dataclass(slots=True)
class WorkflowStage:
    slug: str
    name: str
    progress: int
