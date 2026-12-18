from .agents import planner, proposer, critic
from .constraints import check


def run(goal, reagents, limits, settings, offline=False):
    model = settings["model"]
    steps = planner.plan(goal, model, offline)
    feedback, log = [], []
    for round_no in range(1, settings["max_feedback_rounds"] + 1):
        props = proposer.propose(goal, steps, list(reagents.values()), feedback, model, offline)
        passing, feedback = [], []
        for p in props:
            violations = check(p, reagents, limits)
            log.append({"round": round_no, **p, "violations": violations})
            (feedback.extend(violations) if violations else passing.append(p))
        if passing:
            return {"steps": steps, "routes": critic.rank(passing, reagents, settings["top_k_routes"]),
                    "rounds": round_no, "log": log}
    return {"steps": steps, "routes": [], "rounds": settings["max_feedback_rounds"], "log": log}
