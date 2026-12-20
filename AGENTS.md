# AGENTS.md

Guidance for AI coding agents working in this repository.

## Project
A virtual ECU test bench: simulated ECUs answer UDS diagnostics over a
virtual CAN bus (python-can "virtual" interface); pytest verifies them.

## Commands
- Install: `pip install -e ".[dev]"`
- Test: `pytest`
- Lint and format: `ruff check . --fix` and `ruff format .`

## Rules
- Source code lives in `src/vecu/`, tests in `tests/`.
- Every new feature gets tests in the same change.
- Each test opens its own uniquely named virtual channel (see `tests/conftest.py`), so tests never share state.
- All IDs, DIDs and DTCs are invented. Never add data, names or formats from any real OEM or supplier project.
- Code and comments in English.
