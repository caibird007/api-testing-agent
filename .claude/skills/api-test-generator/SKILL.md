---
name: api-test-generator
description: Generate pytest tests from Swagger/OpenAPI or Postman collections, then run and validate them.
---

# API Test Generator Skill

Generate and run pytest tests from API specifications.

## Workflow

### 1. Generate Tests

**From Swagger URL:**
```bash
python3 api_test_generator.py --mode swagger --url <swagger-url>
```

**From Swagger file:**
```bash
python3 api_test_generator.py --mode swagger --file <path-to-spec>
```

**From Postman collection:**
```bash
python3 api_test_generator.py --mode postman --file <path-to-collection>
```

### 2. Run Tests

```bash
uv run pytest tests/<mode>/test_api.py -v
```

### 3. Validate Results

- All tests should PASS
- Check for common issues:
  - **404**: Path parameters not replaced (e.g., `{petId}` still in URL)
  - **415**: Missing Content-Type header or wrong body format
  - **400/422**: Missing required body parameters

## Generated Test Structure

Each test function:
1. Builds URL with path/query parameters replaced by examples
2. Adds request body if needed
3. Makes HTTP request with `requests`
4. Asserts status code in [200, 201, 204]

## Improvement Rules

When generated tests fail:
1. Identify the failure pattern
2. Fix the generator logic in `api_test_generator.py`
3. Regenerate and re-run tests
4. Repeat until all pass

Common fixes:
- Add path parameter replacement logic
- Add query parameter building
- Include body/schema examples in POST/PUT requests
- Handle Content-Type headers
- Add 204 status code support for DELETE endpoints