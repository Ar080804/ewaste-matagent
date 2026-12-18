# Roadmap and task split

## Week 1: foundations
- [ ] Write `docs/proposal.md`: problem, scope (which metals, which e-waste stream), success metrics
- [ ] Read ACCELMAT (arXiv:2501.13299); write a one-page summary in `docs/notes/`
- [ ] Replace placeholder rows in `data/reagents.csv` with sourced values (10–20 reagents to start)
- [ ] Agree the constraint list in `config/constraints.yaml`

## Week 2: agents
- [ ] Planner prompt + structured JSON output
- [ ] Proposer prompt; one proposal per process step
- [ ] Constraint checker: cost, temperature, pH, hazard class, banned list
- [ ] Feedback loop: violations sent back to the proposer (max N rounds)

## Week 3: evaluation
- [ ] 15–25 benchmark goals in `eval/tasks.yaml` with expert-checked reference answers
- [ ] Metrics: constraint pass rate, agreement with reference, rounds needed, cost per run
- [ ] Baseline: single LLM call with no constraint checker

## Week 4: results and write-up
- [ ] Ablations (with/without critic, with/without feedback loop)
- [ ] Final report and demo
