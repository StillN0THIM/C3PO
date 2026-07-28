from c3po.core.actions import ActionCall, Plan

def stub_plan(goal: str) -> Plan:
    return Plan(goal=goal, steps=[
        ActionCall(step_id="1", action="move_file",
                args={"source": "a.txt", "destination": "b/a.txt"},
                reasoning="hardcoded test step")
    ])