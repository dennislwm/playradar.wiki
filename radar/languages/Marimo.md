---
title: marimo
radar_quadrant: Languages & Frameworks
radar_ring: Assess
radar_position: inner
---

# marimo

marimo is an open-source reactive Python notebook that automatically re-executes dependent cells when upstream cells change. The project is available at github.com/marimo-team/marimo, has approximately 21,100 GitHub stars, and was last updated in May 2026. Notebooks are stored as plain Python files rather than JSON, making them compatible with version control and importable as standard Python modules.

The core difference from Jupyter is reactivity: marimo tracks the dependency graph between cells and re-runs downstream cells automatically when their inputs change. This eliminates the hidden state problem common in Jupyter — cells cannot be run in arbitrary order and produce results that contradict the code, because marimo enforces a consistent execution order at all times.

A marimo notebook can be served as an interactive web application with a single command (`marimo run notebook.py`), deployed as a script (`python notebook.py`), or queried via SQL cells backed by pandas, Polars, or DuckDB. The editor is AI-native with built-in GitHub Copilot integration.

## Radar Assessment

Placed in **Languages & Frameworks / Assess / inner**.

The reactive model solves a structural problem in Jupyter that workarounds like "Restart & Run All" only partially address. In a reactive notebook, every run is reproducible by definition — there is no mechanism for hidden state to accumulate. This matters most for data analysis workflows where results need to be trusted, shared, or reproduced by a colleague.

The plain Python storage format is a meaningful operational advantage over Jupyter's JSON `.ipynb` files: notebooks diff cleanly in pull requests, merge without conflicts, and can be imported in other Python files without tooling. The web app deployment path (a single `marimo run` command) removes the friction of converting analysis notebooks into shareable tools — directly applicable to the same use case as Mesop (Languages/Assess/inner) but from within the notebook workflow rather than a separate framework.

21,100 stars with active development and a rapidly growing community place this well ahead of typical assess-stage projects. Inner position reflects `pip install marimo` as the only entry point and immediate applicability to any Python developer already using Jupyter notebooks.

Trial gate: at least one analysis or data workflow migrated from Jupyter to marimo, with reproducibility confirmed by a colleague running the notebook on a fresh environment and producing identical results.
