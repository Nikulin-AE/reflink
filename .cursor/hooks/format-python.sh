#!/bin/bash
set -euo pipefail

input=$(cat)
file_path=$(printf '%s' "$input" | jq -r '.file_path // .path // empty')

if [[ -z "$file_path" || "$file_path" != *.py ]]; then
  exit 0
fi

if [[ ! -f "$file_path" ]]; then
  exit 0
fi

if command -v uv >/dev/null 2>&1; then
  uv run ruff format "$file_path" >/dev/null || true
elif command -v ruff >/dev/null 2>&1; then
  ruff format "$file_path" >/dev/null || true
fi

exit 0
