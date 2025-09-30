.RECIPEPREFIX := >
.PHONY: qa lint type test hooks

qa: lint type test

lint:
> ruff check .

type:
> mypy .

test:
> pytest -q

hooks:
> pre-commit install
> pre-commit run --all-files
