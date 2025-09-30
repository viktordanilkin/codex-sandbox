# Repository Guidelines

## Project Structure & Module Organization
This sandbox starts empty; add application code under `src/` and mirror domain packages in `tests/` for parity. Keep shared utilities in `src/common/` and export reusable helpers through `__init__.py`. Assets such as fixtures or sample data belong in `tests/fixtures/`. Update `README.md` whenever you add new top-level directories so future agents understand the layout.

## Build, Test, and Development Commands
Use Python 3.11 unless the issue specifies otherwise. Install dependencies with `python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt` once `requirements.txt` exists. Run unit tests locally with `pytest` from the repo root; add `-k` to filter suites while iterating. Linters run through `ruff check .` and formatters via `ruff format .`; integrate them before opening a PR.

## Coding Style & Naming Conventions
Follow PEP 8 with 4-space indentation. Name modules with lowercase underscores and classes in CapWords. Prefer explicit function names that describe behavior, e.g., `parse_submission`. Keep public APIs typed; enforce checks with `mypy src/`. Document non-obvious functions with concise docstrings and limit inline comments to logic that is not self-explanatory.

## Testing Guidelines
Each module in `src/` should ship with a corresponding `tests/test_<module>.py`. Use pytest fixtures for setup and keep assertions focused on observable behavior. Aim for line coverage above 90%; add regression tests when fixing bugs. Mark slow integrations with `@pytest.mark.slow` and guard them behind `pytest -m "not slow"` in CI.

## Commit & Pull Request Guidelines
History is currently empty; adopt Conventional Commits (`feat:`, `fix:`, `chore:`) going forward. Scope commits narrowly so they can be reverted cleanly. Pull requests should summarize intent, note testing performed, and link related issues. Include screenshots or terminal output when changes affect UX or CLI behavior. Seek review before merging any non-trivial feature.
