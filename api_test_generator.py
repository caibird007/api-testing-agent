#!/usr/bin/env python3
"""API Test Generator - Generate pytest tests from Swagger/OpenAPI or Postman collections."""

import argparse
import json
import sys
import urllib.request
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="API Test Generator")
    parser.add_argument("--mode", choices=["swagger", "postman"], required=True,
                        help="Generation mode: swagger or postman")
    parser.add_argument("--file", type=Path, help="Input file path")
    parser.add_argument("--url", type=str, help="Swagger URL (swagger mode only)")
    parser.add_argument("--output", type=Path, help="Output directory (default: tests/{mode})")

    return parser.parse_args()


def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)


def extract_params(operation: dict) -> tuple[list, list]:
    """Extract query params and body params from operation."""
    query_params = []
    body_params = []

    for param in operation.get("parameters", []):
        if param.get("in") == "query":
            query_params.append(param)
        elif param.get("in") == "body":
            body_params.append(param)

    return query_params, body_params


def build_url(path: str, base_url: str, path_params: list) -> str:
    """Build URL with path parameters replaced by examples."""
    url = base_url + path

    for param in path_params:
        name = param.get("name", "")
        example = param.get("example") or param.get("default", "1")
        url = url.replace(f"{{{name}}}", str(example))

    return url


def build_query_string(query_params: list) -> str:
    """Build query string from query parameters."""
    if not query_params:
        return ""

    parts = []
    for param in query_params:
        name = param.get("name", "")
        example = param.get("example") or param.get("default", "")
        if example:
            parts.append(f"{name}={example}")

    return "?" + "&".join(parts) if parts else ""


def generate_postman_tests(collection_path: Path, output_dir: Path):
    """Generate pytest tests from Postman collection."""
    with open(collection_path, "r", encoding="utf-8") as f:
        collection = json.load(f)

    ensure_dir(output_dir)
    test_file = output_dir / "test_api.py"

    imports = ["import pytest", "import requests", "import json"]
    test_functions = []

    for item in collection.get("item", []):
        name = item.get("name", "unnamed")
        request = item.get("request", {})
        method = request.get("method", "GET").lower()
        url = request.get("url", "")
        body = request.get("body", {})
        header = request.get("header", [])

        func_name = "test_" + name.lower().replace(" ", "_").replace("-", "_")

        func_lines = [f"def {func_name}():"]
        func_lines.append(f'    """Test: {name}"""')

        headers = {}
        for h in header:
            if isinstance(h, dict):
                headers[h.get("key", "")] = h.get("value", "")

        func_lines.append(f'    url = "{url}"')

        if method == "get":
            func_lines.append(f'    response = requests.get(url)')
        elif method == "post":
            raw_body = body.get("raw", "{}")
            func_lines.append(f'    payload = json.loads("""{raw_body}""")')
            func_lines.append(f'    response = requests.post(url, json=payload)')
        elif method == "put":
            raw_body = body.get("raw", "{}")
            func_lines.append(f'    payload = json.loads("""{raw_body}""")')
            func_lines.append(f'    response = requests.put(url, json=payload)')
        elif method == "delete":
            func_lines.append(f'    response = requests.delete(url)')
        else:
            func_lines.append(f'    response = requests.request("{method.upper()}", url)')

        func_lines.append(f'    assert response.status_code == 200')
        func_lines.append("")

        test_functions.append("\n".join(func_lines))

    content = "\n\n".join(imports) + "\n\n\n" + "\n\n".join(test_functions)

    with open(test_file, "w", encoding="utf-8") as f:
        f.write(content)

    return test_file


def generate_swagger_tests(spec_data: dict, output_dir: Path):
    """Generate pytest tests from Swagger/OpenAPI spec."""
    ensure_dir(output_dir)

    host = spec_data.get("host", "")
    base_path = spec_data.get("basePath", "")
    schemes = spec_data.get("schemes", ["https"])
    scheme = schemes[0] if schemes else "https"
    base_url = f"{scheme}://{host}{base_path}"

    paths = spec_data.get("paths", {})

    imports = ["import pytest", "import requests", "import json"]
    test_functions = []

    for path, methods in paths.items():
        for method, operation in methods.items():
            if method.upper() not in ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD"]:
                continue

            operation_id = operation.get("operationId", f"{method}_{path.replace('/', '_')}")
            func_name = "test_" + operation_id.lower().replace(" ", "_").replace("-", "_")

            summary = operation.get("summary", operation_id)
            func_lines = [f"def {func_name}():"]
            func_lines.append(f'    """{summary}"""')

            path_params = [p for p in operation.get("parameters", []) if p.get("in") == "path"]
            query_params, body_params = extract_params(operation)

            url = build_url(path, base_url, path_params)
            query_string = build_query_string(query_params)
            if query_string:
                url += query_string

            func_lines.append(f'    url = "{url}"')

            if method.upper() == "GET":
                func_lines.append(f'    response = requests.get(url)')
            elif method.upper() == "POST":
                if body_params:
                    schema = body_params[0].get("schema", {})
                    example = schema.get("example") or schema.get("properties", {})
                    if example:
                        func_lines.append(f'    payload = {json.dumps(example, indent=4)}')
                    else:
                        func_lines.append(f'    payload = {{}}')
                    func_lines.append(f'    response = requests.post(url, json=payload)')
                else:
                    func_lines.append(f'    response = requests.post(url)')
            elif method.upper() == "PUT":
                if body_params:
                    schema = body_params[0].get("schema", {})
                    example = schema.get("example") or {}
                    func_lines.append(f'    payload = {json.dumps(example, indent=4)}')
                else:
                    func_lines.append(f'    payload = {{}}')
                func_lines.append(f'    response = requests.put(url, json=payload)')
            elif method.upper() == "DELETE":
                func_lines.append(f'    response = requests.delete(url)')
            elif method.upper() == "PATCH":
                func_lines.append(f'    payload = {{}}')
                func_lines.append(f'    response = requests.patch(url, json=payload)')
            else:
                func_lines.append(f'    response = requests.request("{method.upper()}", url)')

            func_lines.append(f'    assert response.status_code in [200, 201, 204]')
            func_lines.append("")

            test_functions.append("\n".join(func_lines))

    content = "\n\n".join(imports) + "\n\n\n" + "\n\n".join(test_functions)

    test_file = output_dir / "test_api.py"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write(content)

    return test_file


def fetch_swagger_url(url: str) -> dict:
    """Fetch Swagger spec from URL."""
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    args = parse_args()

    print("=" * 60)
    print("API Test Generator")
    print("=" * 60)
    print(f"[MODE] {args.mode}")
    print("-" * 60)

    output_dir = args.output or Path(f"tests/{args.mode}")

    if args.mode == "swagger":
        if args.file:
            print("[INPUT]")
            print(f"  Source: file://{args.file}")
            with open(args.file, "r", encoding="utf-8") as f:
                spec = json.load(f)
        elif args.url:
            print("[INPUT]")
            print(f"  Source: {args.url}")
            spec = fetch_swagger_url(args.url)
        else:
            print("Error: swagger mode requires --file or --url")
            sys.exit(1)

        print("-" * 60)
        print("[OUTPUT]")
        test_file = generate_swagger_tests(spec, output_dir)
        print(f"  Generated: {test_file}")
        print(f"  Format: pytest")

    elif args.mode == "postman":
        if not args.file:
            print("Error: postman mode requires --file")
            sys.exit(1)

        print("[INPUT]")
        print(f"  Source: file://{args.file}")
        print("-" * 60)
        print("[OUTPUT]")
        test_file = generate_postman_tests(args.file, output_dir)
        print(f"  Generated: {test_file}")
        print(f"  Format: pytest")

    print("=" * 60)
    print("[OK] Generation complete")


if __name__ == "__main__":
    main()