from pydantic import BaseModel

class ActionCall(BaseModel):
    step_id: str
    action: str
    args: dict
    reversible: bool = True
    reasoning: str

class ActionResult(BaseModel):
    step_id: str
    success: bool
    output: str | None = None
    error: str | None = None

class Plan(BaseModel):
    goal: str
    steps: list[ActionCall]