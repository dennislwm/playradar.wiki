---
title: uv
radar_quadrant: Tools
radar_ring: Assess
radar_position: inner
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[TwelveFactorApp]]", "[[PythonSecurityAuditBandit]]"]
---

# uv

uv is an open-source Python package installer and dependency manager written in Rust, developed by Astral (the team behind Ruff). It is a unified replacement for `pip`, `pip-tools`, `virtualenv`, and `pipx`, with a parallel resolver that runs 10–100x faster than pip.

## Key Capabilities

- `uv pip install` — drop-in pip replacement with parallel downloads and a Rust-based resolver
- `uv pip compile` — replaces pip-tools; produces a locked `requirements.txt` from `pyproject.toml` or `requirements.in`
- `uv venv` — fast virtual environment creation
- `uv run` / `uv tool` — replaces pipx for isolated CLI tool execution
- Native `uv.lock` lockfile for fully reproducible environments across platforms
- PEP 517/518/660 compliant; works with existing `pyproject.toml` and `setup.py` projects

## Radar Assessment

uv sits at Tools → Assess inner. By early 2024 it had established broad adoption in the Python community and active CI integration documentation. The drop-in compatibility with pip and pip-tools means migration friction is near zero for existing projects. Inner position reflects immediate applicability to any Python project — replacing pip and pip-tools requires only changing the install command in CI and developer setup scripts. The remaining gate before Trial is confirmed use as the primary dependency manager on at least one active project, validating `uv.lock` stability across environments.
