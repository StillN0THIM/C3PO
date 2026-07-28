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
    
def stub_plan(goal: str) -> Plan:
    return Plan(goal=goal, steps=[
        ActionCall(step_id="1", action="move_file",
                args={"source": "a.txt", "destination": "b/a.txt"},
                reasoning="hardcoded test step")
    ])
    
