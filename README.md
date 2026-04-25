# API Test Generator

Generate pytest test scripts from Swagger/OpenAPI specs or Postman collections.

## Requirements

- Python 3.8+
- `uv` (optional, for dependency management)

```bash
pip install requests pytest
# or
uv sync
```

## Usage

**From Swagger URL:**
```bash
python3 api_test_generator.py --mode swagger --url https://petstore.swagger.io/v2/swagger.json
```

**From Swagger file:**
```bash
python3 api_test_generator.py --mode swagger --file ./openapi.json
```

**From Postman collection:**
```bash
python3 api_test_generator.py --mode postman --file ./collection.json
```

## Project Structure

```
.
├── api_test_generator.py    # Entry point
├── tests/
│   ├── swagger/             # Generated swagger tests
│   └── postman/             # Generated postman tests
├── knowledge_base/          # Documentation and lessons
└── CLAUDE.md                # Claude Code guidance
```

## Knowledge Base

Located in `knowledge_base/` directory.