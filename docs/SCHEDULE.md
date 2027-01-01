# E-Waste MatAgent: Weekly Schedule (MatSoc Winter Project)

**One class a week. Everything else happens asynchronously.**

| | |
|---|---|
| Class | **Every Sunday, 8:00–9:00 PM IST**, online (link in the WhatsApp group) |
| Duration | 6 classes + 1 demo day, **10 Jan – 21 Feb 2027** |
| Mini-projects | Released right after class, **due Saturday 11:59 PM** (the night before the next class) |
| Doubts | WhatsApp group, any time. A mentor replies within 24 hours. No extra live sessions. |
| Completion | At least 4 of 5 mini-projects + the capstone, and at least 5 of 6 classes |

> Dates are tentative. If midsems or a fest clash, shift the whole plan by a week; keep the Sunday rhythm.

---

## At a glance

| Week | Class date | Topic | Mini-project (due Sat 11:59 PM) | Class lead (proposed) |
|---|---|---|---|---|
| 0 | before 10 Jan | Setup (mentors only) | - | All mentors |
| 1 | Sun 10 Jan | E-waste and leaching basics | **MP1:** cited reagent table (due 16 Jan) | Aditya |
| 2 | Sun 17 Jan | Python and LLM APIs | **MP2:** one-agent reagent suggester (due 23 Jan) | Rudra |
| 3 | Sun 24 Jan | Multi-agent design + ACCELMAT | **MP3:** two-agent pipeline (due 30 Jan) | Akshat Kasarwal |
| 4 | Sun 31 Jan | Constraints in code + feedback loop | **MP4:** checker + retry loop (due 6 Feb) | Akshat Mittal |
| 5 | Sun 7 Feb | Evaluation and baselines | **MP5:** baseline comparison (due 13 Feb) | Aditya |
| 6 | Sun 14 Feb | Capstone workshop | **Capstone** + report (due Sat 20 Feb) | All mentors |
| Demo | Sun 21 Feb | Capstone demos (5 min each) | - | All mentors |

Class leads are a proposal: swap among the mentors as needed. Every class has one lead and one support mentor, who runs the chat, attendance and the clock.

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
- [ ] Make this repo a **template repository** so participants can copy it
- [ ] Check that `python -m ewaste_agents.run --goal "Recover copper from PCB fines" --offline` and `pytest` run on a fresh machine
- [ ] Decide how participants get LLM access (free tier, or offline stub only); never share a mentor's API key
- [ ] Create the Google Form for submissions and a sheet for attendance + marks
- [ ] Each mentor reads ACCELMAT (arXiv:2501.13299) once

## Week 1: E-waste and leaching basics (Sun 10 Jan)

- **Learn:** what is inside a circuit board; pyro- vs hydrometallurgy; common lixiviants, oxidants and complexing agents; hazards and why cyanide is a problem
- **Live build:** open `data/reagents.csv`, explain each column, add one real reagent with a source
- **MP1, cited reagent table:** add 5 real reagents to `data/reagents.csv` with cost, temperature range, pH range, hazard level and a `source` (DOI, handbook or SDS link) for each row
- **Checked by:** no `PLACEHOLDER` or `TODO` left in your rows; every source opens and supports the numbers

## Week 2: Python and LLM APIs (Sun 17 Jan)

- **Learn:** calling an LLM from Python, system vs user prompts, asking for JSON, few-shot examples, reading the CSV with pandas
- **Live build:** `llm.py`: one `complete()` call that returns parsed JSON, plus the offline stub
- **MP2, one-agent reagent suggester:** given a goal, a single agent returns 3 reagents with conditions as valid JSON
- **Checked by:** output parses as JSON every time on 5 different goals; works in `--offline` mode

## Week 3: Multi-agent design (Sun 24 Jan)

- **Learn:** why split roles; Planner → Proposer; passing structured output between agents; ACCELMAT in 15 minutes
- **Live build:** `agents/planner.py` splits a goal into steps (pre-treatment, leaching, separation, recovery)
- **MP3, two-agent pipeline:** Planner output goes into the Proposer, which suggests a reagent for each step
- **Checked by:** every planned step gets exactly one proposal; the run log shows both agents' inputs and outputs

## Week 4: Constraints in code (Sun 31 Jan)

- **Learn:** why an LLM must not judge safety; rule checks for cost, temperature, pH, hazard level and banned reagents; feedback loops
- **Live build:** one rule in `constraints.py` with a unit test
- **MP4, checker + retry loop:** all five rules from `config/constraints.yaml`; a rejected proposal goes back to the Proposer with the exact rule it broke, for at most 3 rounds
- **Checked by:** `pytest` passes, with at least one test per rule; a route that breaks a rule never reaches the output

## Week 5: Evaluation (Sun 7 Feb)

- **Learn:** benchmark goals, reference answers, metrics (constraint pass rate, agreement with the reference, rounds needed, cost per run), baselines
- **Live build:** scoring script over `eval/tasks.yaml`
- **MP5, baseline comparison:** 5 benchmark goals with referenced answers; compare a single LLM call (no checker) against the pipeline
- **Checked by:** a results table with both systems on the same goals and one paragraph on what it shows
- **Capstone brief:** released at the end of this class

## Week 6: Capstone workshop (Sun 14 Feb)

- **Class:** no new theory. Report template, demo format, then open debugging on participants' pipelines
- **Capstone:** full pipeline (Planner, Proposer, constraint checker, Critic) running end to end, tests passing, evaluation on at least 10 goals, and a 2–4 page report
- **Due:** Sat 20 Feb, 11:59 PM

## Demo day (Sun 21 Feb)

- 5 minutes per participant or team: one live run + the results table
- Mentors score with the capstone rubric; final marks posted by Wed 24 Feb

---

## Grading (proposal, from the intro deck)

| Part | Weight |
|---|---|
| Capstone pipeline (runs end to end; checker catches every violation) | 35% |
| Mini-projects (5 × 5%, on time) | 25% |
| Analysis and evaluation | 15% |
| Report and presentation | 15% |
| Attendance | 10% |
