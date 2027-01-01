# E-Waste MatAgent

**Constraint-driven multi-agent framework for materials and reagent selection in e-waste extractive metallurgy.**

Given a recovery goal (for example, *"leach copper and gold from crushed PCB fines"*) and a set of plant constraints
(cost, temperature, pH, toxicity, regulation), a team of LLM agents proposes candidate process routes and reagents.
Every proposal is then checked by **deterministic constraint code**, and only routes that pass are ranked and explained.

> Design rule: **agents propose, code decides.** An LLM never gets the final word on safety or feasibility.

Anchor paper: *Hypothesis Generation for Materials Discovery and Design Using Goal-Driven and Constraint-Guided LLM Agents* (ACCELMAT), arXiv:2501.13299.

## How it works

```
 goal + constraints (YAML)
          │
   ┌──────▼──────┐     ┌──────────────┐     ┌──────────────────┐     ┌────────────┐
   │  Planner    │ ──► │  Proposer(s) │ ──► │ Constraint check │ ──► │  Critic /  │ ──► ranked routes
   │  (LLM)      │     │  (LLM)       │     │ (deterministic)  │     │  Ranker    │     + reasons
   └─────────────┘     └──────────────┘     └──────────────────┘     └────────────┘
                              ▲                      │ violations
                              └──────── feedback ────┘
```

| Agent | Job | Owner |
|---|---|---|
| Planner | Breaks the goal into steps (pre-treatment, leaching, separation, recovery) | _TBD_ |
| Proposer | Suggests reagents and conditions for each step | _TBD_ |
| Constraint checker | Hard rules from `config/constraints.yaml`; no LLM | _TBD_ |
| Critic / Ranker | Scores passing routes and writes the explanation | _TBD_ |
| Evaluation | Benchmark tasks and metrics in `eval/` | _TBD_ |

## Quick start

```bash
git clone https://github.com/<your-username>/ewaste-matagent.git
cd ewaste-matagent
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python -m ewaste_agents.run --goal "Recover copper from PCB fines" --offline   # no API key needed
pytest
```

To use a real LLM: `export ANTHROPIC_API_KEY=...` and drop `--offline`.

## Repository layout

```
src/ewaste_agents/
  agents/        planner.py, proposer.py, critic.py   (LLM-facing)
  constraints.py deterministic checks (no LLM)
  llm.py         one place for model calls; offline stub for tests
  pipeline.py    wires the agents together, with a feedback loop
  run.py         command-line entry point
config/          constraints.yaml (plant limits), settings.yaml
data/            reagents.csv: ILLUSTRATIVE placeholder values, replace with sourced data
eval/            benchmark tasks and scoring script
docs/            proposal.md, design notes, meeting notes
tests/           unit tests (run on every pull request)
```

## Data warning

`data/reagents.csv` ships with **placeholder values** so the pipeline runs end to end.
They are not real measurements. Replace each row with values from a cited source and fill the `source` column before using any result.

## Team workflow

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: one issue per task, one branch per issue, pull request with one review before merging into `main`.

## Status

Early scaffold. Class dates and weekly plan: [docs/SCHEDULE.md](docs/SCHEDULE.md). Task split: [docs/ROADMAP.md](docs/ROADMAP.md).
