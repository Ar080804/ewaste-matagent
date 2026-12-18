"""Single place for model calls. Offline mode returns canned JSON so tests and demos run without a key."""
import json
import os
import re

OFFLINE_RESPONSES = {
    "planner": {"steps": ["pre-treatment", "leaching", "recovery"]},
    "proposer": {"proposals": [
        {"step": "leaching", "reagent": "reagent_A", "temp_c": 60, "ph": 1, "why": "offline example"},
        {"step": "leaching", "reagent": "reagent_C", "temp_c": 30, "ph": 10, "why": "offline example"},
        {"step": "leaching", "reagent": "reagent_D", "temp_c": 50, "ph": 8, "why": "offline example"},
    ]},
    "critic": {"scores": {}},
}


def complete(role: str, system: str, user: str, model: str, offline: bool = False) -> dict:
    """Return parsed JSON from the model. `role` picks the offline stub."""
    if offline or not os.environ.get("ANTHROPIC_API_KEY"):
        return json.loads(json.dumps(OFFLINE_RESPONSES[role]))
    import anthropic
    msg = anthropic.Anthropic().messages.create(
        model=model, max_tokens=1500, system=system,
        messages=[{"role": "user", "content": user}],
    )
    text = msg.content[0].text
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        raise ValueError(f"{role}: model did not return JSON")
    return json.loads(match.group(0))
