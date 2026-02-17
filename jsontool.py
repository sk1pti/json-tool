#!/usr/bin/env python3
"""JSON Formatter/Validator - Format, validate, and query JSON."""

import json
import sys
import argparse

def load_json(source):
    """Load JSON from file or stdin."""
    if isinstance(source, str):
        with open(source) as f:
            return json.load(f)
    else:
        return json.load(source)

def format_json(data, indent: int = 2):
    """Format JSON with indentation."""
    return json.dumps(data, indent=indent, ensure_ascii=False)

def minify_json(data):
    """Remove all whitespace."""
    return json.dumps(data, separators=(',', ':'), ensure_ascii=False)

def validate_json(source) -> bool:
    """Validate JSON syntax."""
    try:
        load_json(source)
        return True
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON: {e}")
        return False

def query_json(data, query: str):
    """Query JSON using dot notation."""
    keys = query.split('.')
    result = data
    for key in keys:
        if key.endswith(']') and '[' in key:
            # Handle array access like "users[0]"
            base_key, index = key.rsplit('[', 1)
            index = int(index.rstrip(']'))
            result = result.get(base_key, []) if base_key else result
            if isinstance(result, list) and index < len(result):
                result = result[index]
            else:
                return None
        else:
            result = result.get(key, {})
    return result

def json_to_table(data, query: str = None):
    """Convert JSON array to table."""
    if query:
        data = query_json(data, query)
    
    if not isinstance(data, list):
        print("❌ Data is not an array")
        return
    
    if not data:
        print("Empty array")
        return
    
    # Get all keys
    keys = set()
    for item in data:
        if isinstance(item, dict):
            keys.update(item.keys())
    keys = sorted(keys)
    
    # Calculate column widths
    widths = {}
    for key in keys:
        widths[key] = len(key)
        for item in data:
            if isinstance(item, dict) and key in item:
                val = str(item[key])
                widths[key] = max(widths[key], len(val))
    
    # Print header
    header = " | ".join(key.ljust(widths[key]) for key in keys)
    print(header)
    print("-" * len(header))
    
    # Print rows
    for item in data:
        if isinstance(item, dict):
            row = " | ".join(str(item.get(key, "")).ljust(widths[key]) for key in keys)
            print(row)

def main():
    parser = argparse.ArgumentParser(description="JSON Formatter/Validator")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    format_parser = subparsers.add_parser("format", help="Format JSON")
    format_parser.add_argument("file", nargs="?", help="JSON file (stdin if omitted)")
    format_parser.add_argument("--indent", type=int, default=2, help="Indent size")
    
    subparsers.add_parser("minify", help="Minify JSON").add_argument("file", nargs="?")
    
    subparsers.add_parser("validate", help="Validate JSON").add_argument("file", nargs="?")
    
    query_parser = subparsers.add_parser("query", help="Query JSON")
    query_parser.add_argument("query", help="JSONPath query")
    query_parser.add_argument("file", nargs="?")
    
    table_parser = subparsers.add_parser("table", help="Convert to table")
    table_parser.add_argument("query", nargs="?", help="Array query")
    table_parser.add_argument("file", nargs="?")
    
    subparsers.add_parser("pretty", help="Pretty print from stdin")
    
    args = parser.parse_args()
    
    # Read JSON
    data = None
    if args.file:
        try:
            data = load_json(args.file)
        except FileNotFoundError:
            print(f"❌ File not found: {args.file}")
            return
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON: {e}")
            return
    elif args.command in ["pretty"]:
        data = json.load(sys.stdin)
    
    if args.command == "format":
        print(format_json(data, args.indent))
    elif args.command == "minify":
        print(minify_json(data))
    elif args.command == "validate":
        if validate_json(data if args.file else json.dumps(data)):
            print("✅ Valid JSON")
    elif args.command == "query":
        result = query_json(data, args.query)
        if isinstance(result, (dict, list)):
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(result)
    elif args.command == "table":
        json_to_table(data, args.query)

if __name__ == "__main__":
    main()
