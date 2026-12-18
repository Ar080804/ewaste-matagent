# Contributing

1. **Pick or open an issue.** Assign yourself so two people don't do the same work.
2. **Branch from `main`:** `git checkout -b <your-name>/<short-task>` (e.g. `aditya/constraint-checker`).
3. **Commit small and often** with clear messages: `Add pH range check to constraint checker`.
4. **Run tests before pushing:** `pytest`.
5. **Open a pull request** into `main`, link the issue (`Closes #12`), and ask one teammate to review.
6. **Never push directly to `main`.** Never commit API keys or `.env` files.

## Code style
- Python 3.10+, type hints on public functions.
- Keep LLM calls inside `llm.py`; agents call `llm.complete(...)`.
- Anything that decides safety or feasibility goes in `constraints.py`, not in a prompt.

## Data
Every new row in `data/` needs a `source` (paper DOI, handbook, or SDS link).
