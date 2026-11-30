# Repository Guide

This repository contains weekly AI and software-engineering lab assignments, not one unified application. Keep work scoped to the requested assignment and preserve existing reports, datasets, generated files, and source backups unless the task specifically requires changing them.

## Repository layout

- `AI4SE_Playground/playground/` contains the Python playground package and its unit tests. See `AI4SE_Playground/AGENTS.md` for package-specific conventions and test instructions.
- `Assessments/` contains assessment documents.
- `Week_03_Prompting/` contains prompting assignments, evaluation scripts, and data.
- `Week_04_Requirements/` contains requirements-analysis materials, a document corpus, and a LangGraph implementation. Its dependencies are listed in `Week_04_Requirements/Task_1/requirements.txt`.
- `Week_05_Designing/` contains design tasks, notes, comparisons, and architecture decision records.
- `Week_06_Implementation/` contains implementation and retrieval assignments, scripts, generated data, reports, and source backups.
- `Week_08_Dissecting/` contains coding-assistant assignments and related documentation.

## Working in the repository

- There is no repository-wide build or test command. Use the instructions and dependencies for the specific assignment being changed.
- Do not assume a script can be run without its required input files, model downloads, credentials, or assignment-specific dependencies.
- Keep assignment outputs in their existing task directories and follow the task's requested output format.
- Treat data files and source backups as assignment artifacts; do not overwrite or regenerate them as incidental cleanup.
