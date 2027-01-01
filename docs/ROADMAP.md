# Roadmap and task split

Five weeks, one class a week. Dates, class format and mentor duties are in [SCHEDULE.md](SCHEDULE.md).

## Week 1: e-waste basics + LLM APIs (MP1)
- [ ] Replace placeholder rows in `data/reagents.csv` with sourced values
- [ ] Agree the constraint list in `config/constraints.yaml`
- [ ] `llm.py`: one `complete()` call returning parsed JSON, plus the offline stub

## Week 2: multi-agent design (MP2)
- [ ] Planner prompt + structured JSON output
- [ ] Proposer prompt; one proposal per process step
- [ ] One-page ACCELMAT (arXiv:2501.13299) summary in `docs/notes/`

## Week 3: constraints in code (MP3)
- [ ] Constraint checker: cost, temperature, pH, hazard level, banned list (one test per rule)
- [ ] Feedback loop: violations sent back to the Proposer, max 3 rounds

## Week 4: evaluation + Critic (MP4 + capstone)
- [ ] Benchmark goals in `eval/tasks.yaml` with referenced answers
- [ ] Metrics: constraint pass rate, agreement with reference, rounds needed, cost per run
- [ ] Baseline: single LLM call with no constraint checker
- [ ] Critic / Ranker with written reasons
- [ ] Capstone report

## Week 5: demo day (Sun 7 Feb)
