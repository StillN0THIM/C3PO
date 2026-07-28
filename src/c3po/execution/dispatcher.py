def stub_dispatch(step: ActionCall) -> ActionResult:
    print(f"[stub] would run: {step.action}({step.args})")
    return ActionResult(step_id=step.step_id, success=True)