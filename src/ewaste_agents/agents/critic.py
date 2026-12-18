"""Ranks routes that already passed the constraint checker. Scoring is deterministic here;
swap in an LLM-written explanation later, but keep the ranking numbers in code."""


def rank(passing: list[dict], reagents: dict, top_k: int) -> list[dict]:
    def score(p):
        r = reagents[p["reagent"]]
        return r["hazard_level"] * 100 + r["cost_inr_per_kg"]   # lower is better
    ranked = sorted(passing, key=score)
    for p in ranked:
        r = reagents[p["reagent"]]
        p["reason"] = f"hazard {r['hazard_level']}, cost {r['cost_inr_per_kg']} INR/kg"
    return ranked[:top_k]
