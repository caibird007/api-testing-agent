# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

API Test Generator - generates pytest test scripts from API specifications (Swagger/OpenAPI or Postman collections).

## Commands

**Install dependencies:**
```bash
uv sync
```

**Generate tests:**
```bash
python3 api_test_generator.py --mode swagger --url https://petstore.swagger.io/v2/swagger.json
python3 api_test_generator.py --mode swagger --file ./spec.json
python3 api_test_generator.py --mode postman --file ./collection.json
```

**Run tests:**
```bash
uv run pytest tests/swagger/test_api.py -v
uv run pytest tests/postman/test_api.py -v
```

## Code Style

- Python type hints required for function signatures
- Use pathlib.Path instead of os.path
- Async not used in this project

## Dependencies

Use uv to manage dependencies:
```bash
uv sync
uv add pytest requests
```

**Rule**: When code needs external libraries, add them to `pyproject.toml`. Never require users to manually install dependencies.

## Development Rules

**Deliver Working Code**: When user asks to implement X, deliver complete and usable X. No skeleton + TODO.
- Check: if code has `# TODO` or `pass` placeholders, the feature is not complete

**Verify by Running**: After completing a feature, actually run commands to verify output. Don't just say "done".

## Architecture

- `api_test_generator.py` - entry point with two generation modes
  - `swagger` mode: reads OpenAPI/Swagger spec (file or URL), generates `tests/swagger/test_api.py`
  - `postman` mode: reads Postman collection JSON, generates `tests/postman/test_api.py`
- Generated test files use `pytest` + `requests` libraries
- `tests/` directory contains generated output per mode