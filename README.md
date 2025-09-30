# codex sandbox

## Running the greeting script
- `python hello.py` prints `Hello, Codex`.
- `python hello.py --name Viktor` prints `Hello, Viktor`.
- `python hello.py --name Viktor --shout` prints `HELLO, VIKTOR`.

## Running tests
- (Optional) create a virtual environment and install pytest: `pip install pytest`.
- Run `pytest` from the repository root to execute the unit suite.

## Quality gates
- Install hooks (once): `pre-commit install`
- Run all hooks on current tree: `pre-commit run --all-files`
- Lint only: `ruff check .`
- Type check: `mypy .`
- Tests: `pytest -q`
