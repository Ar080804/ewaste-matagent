import argparse
import json
from pathlib import Path
import yaml
from .constraints import load_reagents
from .pipeline import run

ROOT = Path(__file__).resolve().parents[2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--goal", required=True)
    ap.add_argument("--offline", action="store_true", help="no API key needed")
    a = ap.parse_args()
    limits = yaml.safe_load(open(ROOT / "config/constraints.yaml"))
    settings = yaml.safe_load(open(ROOT / "config/settings.yaml"))
    reagents = load_reagents(ROOT / "data/reagents.csv")
    out = run(a.goal, reagents, limits, settings, offline=a.offline)
    print(json.dumps({k: out[k] for k in ("steps", "rounds", "routes")}, indent=2))
    rejected = [l for l in out["log"] if l["violations"]]
    if rejected:
        print("\nRejected by constraint checker:")
        for l in rejected:
            print(" -", "; ".join(l["violations"]))


if __name__ == "__main__":
    main()
