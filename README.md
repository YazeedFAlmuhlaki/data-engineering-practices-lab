# Data Engineering Practices Lab

## Overview

A hands-on engineering lab dedicated to exploring, implementing, and understanding the software engineering practices behind reliable, reproducible, and maintainable data pipelines.

While data engineering often focuses on data ingestion, transformation, storage, and orchestration, building dependable data systems also requires strong software engineering foundations. This repository provides a controlled environment for developing and experimenting with those foundations.

## Objectives

- Build reproducible Python environments and manage project dependencies effectively.
- Develop automated tests that validate application behavior and detect regressions.
- Automate verification through continuous integration.
- Understand professional Git workflows, branching strategies, and pull requests.
- Explore mechanisms for enforcing code quality and engineering standards.
- Understand security practices that help prevent accidental exposure of sensitive information.
- Develop engineering habits that can be applied to real-world data systems.

## Engineering Scope

| Area | Concepts and Technologies |
|---|---|
| Python environments | Python, virtual environments, uv |
| Dependency management | pyproject.toml, dependency resolution, lockfiles |
| Software testing | pytest, unit testing, exception testing, regression testing |
| Continuous integration | GitHub Actions, runners, workflows, automated checks |
| Version control | Git, feature branches, pull requests |
| Quality enforcement | Branch protection, required status checks |
| Local automation | Git hooks, pre-commit |
| Security | Secret detection, Gitleaks |
| Code quality | Ruff, linting, static analysis |

The scope represents the learning objectives of this evolving lab rather than a claim that every listed practice has already been implemented.

## Methodology

The repository follows an experiment-driven approach to learning engineering concepts:

1. Identify the underlying engineering problem.
2. Understand the problem before introducing a solution.
3. Implement the relevant tool or practice.
4. Deliberately introduce failures and observe system behavior.
5. Investigate the results and understand the underlying mechanisms.
6. Apply the acquired knowledge to larger data engineering projects.

The emphasis is on understanding why engineering practices exist, how they work, and when they should be applied, rather than simply adopting tools or copying configurations.

## Getting Started

### Prerequisites

- Git
- uv
- Python 3.12-compatible environment

### Clone the repository

```bash
git clone https://github.com/YazeedFAlmuhlaki/data-engineering-practices-lab.git
cd data-engineering-practices-lab
```

### Recreate the project environment

```bash
uv sync --locked
```

### Execute the automated tests

```bash
uv run python -m pytest -v
```

## Repository Philosophy

The application logic is intentionally kept simple to isolate and study engineering concepts without introducing unnecessary business complexity.

Experimental branches and historical commits may contain deliberate bugs, failing tests, or incomplete configurations. These are intentional parts of the learning process, designed to demonstrate how engineering tools detect failures and help prevent regressions.

## Relevance to Data Engineering

Reliable data pipelines require more than working extraction and transformation logic. They also depend on reproducible environments, automated verification, controlled code changes, security awareness, and maintainable codebases.

The practices explored in this repository establish foundations for developing more complex and production-oriented data engineering systems.

## Project Status

An ongoing, hands-on learning initiative focused on developing practical software engineering foundations for data engineering.
