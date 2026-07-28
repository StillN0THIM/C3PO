from c3po.planning.planner import stub_plan
from c3po.execution.dispatcher import stub_dispatch

def run(goal: str):
    plan = stub_plan(goal)
    for step in plan.steps:
        result = stub_dispatch(step)
        if not result.success:
            break  # replan hook goes here later
    return plan