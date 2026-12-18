import json
from ..llm import complete

SYSTEM = ("You propose reagents and operating conditions for each process step. "
          "Use ONLY reagent names from the provided list. "
          "Return JSON only: {\"proposals\": [{\"step\", \"reagent\", \"temp_c\", \"ph\", \"why\"}]}.")


def propose(goal: str, steps: list[str], reagents: list[dict], feedback: list[str],
            model: str, offline: bool) -> list[dict]:
    user = (f"Goal: {goal}\nSteps: {steps}\n"
            f"Available reagents: {json.dumps([r['name'] + ' (' + r['role'] + ')' for r in reagents])}\n"
            f"Rejected last round, do not repeat: {feedback or 'none'}")
    return complete("proposer", SYSTEM, user, model, offline)["proposals"]
