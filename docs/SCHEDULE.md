# E-Waste MatAgent: Weekly Schedule (MatSoc Winter Project)

**Five weeks. One class a week. Everything else happens asynchronously.**

| | |
|---|---|
| Class | **Every Sunday, 8:00–9:00 PM IST**, online (link in the WhatsApp group) |
| Duration | **5 weeks: Sun 10 Jan – Sun 7 Feb 2027** (4 teaching classes + demo day) |
| Mini-projects | Released right after class, **due Saturday 11:59 PM** (the night before the next class) |
| Doubts | WhatsApp group, any time. A mentor replies within 24 hours. No extra live sessions. |
| Completion | At least 3 of 4 mini-projects + the capstone, and at least 4 of 5 classes |

> Dates are tentative. If the start moves, shift every date by the same number of weeks; keep the Sunday rhythm.

---

## At a glance

| Week | Class date | Topic | Submit (Sat 11:59 PM) | Class lead (proposed) |
|---|---|---|---|---|
| 0 | before 10 Jan | Setup (mentors only) | - | All mentors |
| 1 | Sun 10 Jan | E-waste basics + LLM APIs | **MP1:** cited reagent table + one-agent suggester (16 Jan) | Aditya |
| 2 | Sun 17 Jan | Multi-agent design + ACCELMAT | **MP2:** Planner → Proposer pipeline (23 Jan) | Rudra |
| 3 | Sun 24 Jan | Constraints in code + feedback loop | **MP3:** checker + retry loop (30 Jan) | Akshat Kasarwal |
| 4 | Sun 31 Jan | Evaluation + Critic; capstone brief | **MP4:** baseline comparison (Fri 5 Feb) + **Capstone** (Sat 6 Feb) | Akshat Mittal |
| 5 | Sun 7 Feb | **Demo day** (5 min each) | - | All mentors |

Class leads are a proposal: swap among the mentors as needed. Every class has one lead and one support mentor, who runs the chat, attendance and the clock.

Why this shape: five weeks with one class each leaves room for only four teaching classes, so the chemistry basics become a **pre-read** before Week 1 and the capstone is built during Week 4, using the pieces from MP1–MP3.

---

## How every class runs (60 minutes)

| Minutes | Block | What happens |
|---|---|---|
| 0–5 | Recap | 3 quick questions on last week; common mistakes seen in submissions |
| 5–25 | Concept | The one idea of the week, with a materials example |
| 25–45 | Live build | Lead codes the week's piece live in this repo; participants follow along |
| 45–55 | Mini-project brief | What to submit, how it is checked, starter hints |
| 55–60 | Q&A + attendance | Support mentor takes attendance |

## Mentor rhythm (every week)

| Day | Who | Task |
|---|---|---|
| Sun, after class | Lead | Post the mini-project as a GitHub issue + WhatsApp message; upload slides and the recording |
| Mon–Tue | All | Answer doubts on WhatsApp (24-hour reply rule) |
| Wed | All | Grade last week's submissions with the rubric; post marks and 2–3 common mistakes |
| Thu | Next lead | Share the draft slides and live-build code with the other mentors |
| Fri | Next lead + support | 20-minute dry run; fix the live-build code so it runs cleanly |
| Sat 11:59 PM | Participants | Mini-project deadline |

**Submission:** each participant keeps their own GitHub repo (made from this one) and submits the link + commit hash through the Google Form. Late policy (proposal): up to 24 hours late = half marks, after that = 0.

---

## Week 0: setup (mentors, before Sun 10 Jan)

- [ ] Fix class time and post the meet link + this schedule in the WhatsApp group
- [ ] Share the **pre-read** (by Wed 6 Jan): what is inside a circuit board, pyro- vs hydrometallurgy, common lixiviants/oxidants and their hazards (2–3 short sources)
- [ ] Make this repo a **template repository** so participants can copy it
- [ ] Check that `python -m ewaste_agents.run --goal "Recover copper from PCB fines" --offline` and `pytest` run on a fresh machine
- [ ] Decide how participants get LLM access (free tier, or offline stub only); never share a mentor's API key
- [ ] Create the Google Form for submissions and a sheet for attendance + marks
- [ ] Each mentor reads ACCELMAT (arXiv:2501.13299) once

## Week 1: E-waste basics + LLM APIs (Sun 10 Jan)

- **Learn:** 10-minute recap of the pre-read (reagents, conditions, hazards, why cyanide is a problem), then calling an LLM from Python, system vs user prompts, JSON output, reading the CSV with pandas
- **Live build:** add one real reagent to `data/reagents.csv` with a source; then `llm.py` with one `complete()` call that returns parsed JSON, plus the offline stub
- **MP1:** (a) add 5 real reagents to `data/reagents.csv` with cost, temperature range, pH range, hazard level and a `source` for each row; (b) a single agent that, given a goal, returns 3 reagents with conditions as valid JSON
- **Checked by:** no `PLACEHOLDER` or `TODO` left in your rows and every source supports the numbers; output parses as JSON on 5 different goals and works in `--offline` mode

## Week 2: Multi-agent design (Sun 17 Jan)

- **Learn:** why split roles; Planner → Proposer; passing structured output between agents; ACCELMAT in 15 minutes
- **Live build:** `agents/planner.py` splits a goal into steps (pre-treatment, leaching, separation, recovery)
- **MP2, two-agent pipeline:** Planner output goes into the Proposer, which suggests a reagent for each step
- **Checked by:** every planned step gets exactly one proposal; the run log shows both agents' inputs and outputs

## Week 3: Constraints in code (Sun 24 Jan)

- **Learn:** why an LLM must not judge safety; rule checks for cost, temperature, pH, hazard level and banned reagents; feedback loops
- **Live build:** one rule in `constraints.py` with a unit test
- **MP3, checker + retry loop:** all five rules from `config/constraints.yaml`; a rejected proposal goes back to the Proposer with the exact rule it broke, for at most 3 rounds
- **Checked by:** `pytest` passes, with at least one test per rule; a route that breaks a rule never reaches the output

## Week 4: Evaluation + Critic (Sun 31 Jan)

- **Learn:** benchmark goals, reference answers, metrics (constraint pass rate, agreement with the reference, rounds needed, cost per run), baselines; the Critic that ranks passing routes with reasons
- **Live build:** scoring script over `eval/tasks.yaml`
- **MP4, baseline comparison (due Fri 5 Feb):** 5 benchmark goals with referenced answers; a single LLM call (no checker) vs the pipeline, in one results table with one paragraph on what it shows
- **Capstone brief (given in this class, due Sat 6 Feb, 11:59 PM):** full pipeline (Planner, Proposer, constraint checker, Critic) running end to end, tests passing, evaluation on at least 10 goals, and a 2–3 page report. MP4's table goes straight into the report.

## Week 5: Demo day (Sun 7 Feb)

- 5 minutes per participant or team: one live run + the results table
- Mentors score with the capstone rubric; final marks posted by Wed 10 Feb

---

## Grading (proposal, adapted from the intro deck)

| Part | Weight |
|---|---|
| Capstone pipeline (runs end to end; checker catches every violation) | 35% |
| Mini-projects (4 × 6.25%, on time) | 25% |
| Analysis and evaluation | 15% |
| Report and demo | 15% |
| Attendance | 10% |
