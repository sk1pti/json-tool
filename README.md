# 📋 JSON Formatter/Validator

Format, validate, and query JSON.

## Features

- Format JSON with indentation
- Validate JSON syntax
- Minify JSON
- Query JSONPath
- Convert to CSV/Table

## Installation

```bash
git clone https://github.com/username/json-tools.git
cd json-tools
pip install -r requirements.txt
```

## Usage

```bash
# Format JSON
python jsontool.py format data.json

# Minify JSON
python jsontool.py minify data.json

# Validate JSON
python jsontool.py validate data.json

# Query JSONPath
python jsontool.py query "data.users[*].name" file.json

# Convert to table
python jsontool.py table "data.users[*]" users.json

# Pretty print from stdin
echo '{"name":"John"}' | python jsontool.py pretty
```

## Options

```
format    Format JSON (indent: 2, 4, spaces, tabs)
minify    Remove all whitespace
validate  Check JSON syntax
query     JSONPath query
table     Convert array to table
key       Extract specific key
```
