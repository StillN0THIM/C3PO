# The shared contract

This is the one thing both sides of the project must agree on before writing any real logic.
Everything else can change independently as long as this doesn't.

## `ActionCall` — what Person A produces

Defined in `shared/action_types.py`. One `ActionCall` is one step in a plan:

```json
{
  "step_id": "b6b1b1a2-...",
  "action": "move_file",
  "args": { "source": "C:/Users/x/Downloads/report.pdf", "destination": "D:/Archive/report.pdf" },
  "reversible": true,
  "reasoning": "user asked to archive the downloaded report"
}
```

A `Plan` is just a goal plus an ordered list of `ActionCall`s.

## `ActionResult` — what Person B returns

```json
{
  "step_id": "b6b1b1a2-...",
  "success": true,
  "output": null,
  "error": null,
  "undo_token": "log:4471"
}
```

## Rules for changing this

1. Any new action type goes into the `ActionName` enum in `shared/action_types.py` first —
   not invented ad hoc inside either side's code.
2. Every new action type needs a corresponding function in `person_b_hands/modules/` before
   Person A's planner is allowed to emit it.
3. `reversible: false` is reserved for the denylist cases from the project plan (unrestricted
   delete, anything outside a working directory) — default is `true`.
4. Run `python scripts/export_schema.py` after any change to `action_types.py` so
   `schemas/action_schema.json` stays in sync.
