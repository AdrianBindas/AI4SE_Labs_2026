# AGENTS.md

Coursework repo for the AI4SE (AI for Software Engineering) labs, 2026. Mostly assignment write-ups (Markdown) plus small Python scripts. Windows + PowerShell environment.

## Layout
- `Week_03_Prompting/Assignments/Task_{1,2,3}` – prompting exercises. Task_2 has subfolders per framework (OODA, ICIO, RISEN) that each hold a copy of the restaurants dataset, predictions CSV and report. `Task_2/data/evaluate_retrieval_predictions.py` scores predictions. Task_3 has `task3_metrics.py` and `metrics_data.py`, with CSV and JSON outputs.
- `Week_04_Requirements/Task_1` – requirements assignment.
- `Week_05_Designing` – design records, ADR-001 (onesport architecture), and an architecture-skill comparison (`Task3_SKILL.md`).
- `Week_06_Implementation` – `rag/` (RAG implementation), `tests/`, `Reports/`, `Assignments/`. It has a `.env` with secrets. Don't read it, echo it or commit it.
- `Week_08_Dissecting/Assignments` – the latest week.
- `AI4SE_Playground/` – a separate nested git repo (it has its own `.git`). It contains a Python package `playground/playground` (orders, inventory, pricing, events and so on) with pytest tests in `playground/tests`. Run git commands for it from inside that folder.
- `.github/skills/architecture-proposal-adr/SKILL.md` – a skill for writing ADRs.

## Conventions and tooling
- Python >= 3.13. The root `pyproject.toml` has no dependencies. Check for a per-folder config before assuming a tool is available.
- Tests use pytest (`.pytest_cache` is gitignored). Run them from the folder that owns the tests, e.g. `cd AI4SE_Playground\playground; python -m pytest`.
- The shell is PowerShell, so chain commands with `;`, not `&&`.
- Datasets are duplicated across the Task_2 subfolders. Edit the copy that belongs to the task you're working on.
- Check each week's `Task*.md` or assignment file first. It states the requirements and expected deliverables, and the reports and records are graded artifacts.
- Don't commit unless asked. `.env`, `.venv` and `__pycache__` are gitignored.
