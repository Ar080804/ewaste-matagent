from pathlib import Path
import yaml
from ewaste_agents.constraints import load_reagents, check
from ewaste_agents.pipeline import run

ROOT = Path(__file__).resolve().parents[1]
R = load_reagents(ROOT / "data/reagents.csv")
L = yaml.safe_load(open(ROOT / "config/constraints.yaml"))


def test_pass():
    assert check({"reagent": "reagent_A", "temp_c": 60, "ph": 1}, R, L) == []


def test_hazard_and_cost_rejected():
    v = check({"reagent": "reagent_C", "temp_c": 30, "ph": 10}, R, L)
    assert any("hazard" in x for x in v) and any("cost" in x for x in v)


def test_unknown_reagent():
    assert check({"reagent": "made_up", "temp_c": 30, "ph": 7}, R, L)


def test_ph_out_of_range():
    assert any("pH" in x for x in check({"reagent": "reagent_A", "temp_c": 60, "ph": 5}, R, L))


def test_offline_pipeline_only_returns_passing_routes():
    s = yaml.safe_load(open(ROOT / "config/settings.yaml"))
    out = run("Recover copper from PCB fines", R, L, s, offline=True)
    assert out["routes"] and all(check(r, R, L) == [] for r in out["routes"])
