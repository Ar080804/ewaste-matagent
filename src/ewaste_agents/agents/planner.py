from ..llm import complete

SYSTEM = ("You plan hydrometallurgical recovery routes for e-waste. "
          "Return JSON only: {\"steps\": [\"...\", ...]} with 2-5 process steps.")


def plan(goal: str, model: str, offline: bool) -> list[str]:
    return complete("planner", SYSTEM, f"Goal: {goal}", model, offline)["steps"]
