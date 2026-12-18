"""Deterministic feasibility and safety checks. No LLM in this file."""
import csv
from pathlib import Path


def load_reagents(path: str | Path) -> dict[str, dict]:
    out = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            cost = row["cost_inr_per_kg"].replace("PLACEHOLDER_", "")
            out[row["name"]] = {
                "name": row["name"], "role": row["role"], "cost_inr_per_kg": float(cost),
                "min_temp_c": float(row["min_temp_c"]), "max_temp_c": float(row["max_temp_c"]),
                "ph_min": float(row["ph_min"]), "ph_max": float(row["ph_max"]),
                "hazard_level": int(row["hazard_level"]), "source": row["source"],
            }
    return out


def check(proposal: dict, reagents: dict[str, dict], limits: dict) -> list[str]:
    """Return a list of violations; empty list means the proposal passes."""
    name = proposal.get("reagent")
    if name not in reagents:
        return [f"{name}: not in reagent database"]
    r, v = reagents[name], []
    t, ph = float(proposal["temp_c"]), float(proposal["ph"])
    if name in limits.get("banned_reagents", []):
        v.append(f"{name}: banned")
    if r["cost_inr_per_kg"] > limits["max_reagent_cost_inr_per_kg"]:
        v.append(f"{name}: cost {r['cost_inr_per_kg']} > {limits['max_reagent_cost_inr_per_kg']}")
    if r["hazard_level"] > limits["max_hazard_level"]:
        v.append(f"{name}: hazard {r['hazard_level']} > {limits['max_hazard_level']}")
    if not (limits["temperature_c"]["min"] <= t <= limits["temperature_c"]["max"]):
        v.append(f"{name}: {t} C outside plant range")
    if not (r["min_temp_c"] <= t <= r["max_temp_c"]):
        v.append(f"{name}: {t} C outside reagent range")
    if not (r["ph_min"] <= ph <= r["ph_max"]):
        v.append(f"{name}: pH {ph} outside reagent range")
    return v
