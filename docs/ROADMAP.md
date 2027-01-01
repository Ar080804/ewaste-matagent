# Roadmap and task split

Six weeks, one class a week. Dates, class format and mentor duties are in [SCHEDULE.md](SCHEDULE.md).

## Week 1: e-waste and leaching basics (MP1)
- [ ] Replace placeholder rows in `data/reagents.csv` with sourced values
- [ ] Agree the constraint list in `config/constraints.yaml`

## Week 2: Python and LLM APIs (MP2)
- [ ] `llm.py`: one `complete()` call returning parsed JSON, plus the offline stub
- [ ] Single-agent reagent suggester

## Week 3: multi-agent design (MP3)
- [ ] Planner prompt + structured JSON output
- [ ] Proposer prompt; one proposal per process step
- [ ] One-page ACCELMAT (arXiv:2501.13299) summary in `docs/notes/`

## Week 4: constraints in code (MP4)
- [ ] Constraint checker: cost, temperature, pH, hazard level, banned list (one test per rule)
- [ ] Feedback loop: violations sent back to the Proposer, max 3 rounds

## Week 5: evaluation (MP5)
- [ ] Benchmark goals in `eval/tasks.yaml` with referenced answers
- [ ] Metrics: constraint pass rate, agreement with reference, rounds needed, cost per run
- [ ] Baseline: single LLM call with no constraint checker

## Week 6: capstone
- [ ] Critic / Ranker with written reasons
- [ ] Ablations (with/without critic, with/without feedback loop)
- [ ] Final report and demo (demo day: Sun 21 Feb)
