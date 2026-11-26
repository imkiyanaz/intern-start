# Weather Card

Week 01 - Day 3 - Task 01.3.C

A Python project using uv and Rich to display a colored panel in the terminal.

## Run the project

`uv run main.py`

## Project files

- `pyproject.toml`: Stores project information and dependencies. Must be committed.
- `uv.lock`: Stores exact package versions. Must be committed.
- `.python-version`: Specifies the Python version for the project. Must be committed.
- `.venv/`: Contains the virtual environment and installed packages. Must not be committed.

## Environment recreation

I deleted the `.venv` directory and ran `uv run main.py` again.

uv recreated the virtual environment and installed 5 packages in 8ms.

The program ran successfully after recreation.