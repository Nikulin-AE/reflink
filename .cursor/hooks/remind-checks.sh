#!/bin/bash
set -euo pipefail

input=$(cat)
status=$(printf '%s' "$input" | jq -r '.status // empty')

if [[ "$status" == "aborted" ]]; then
  exit 0
fi

if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  changed=$(git diff --name-only HEAD -- '*.py' 'pyproject.toml' 'tests' 'src' || true)
  untracked=$(git ls-files --others --exclude-standard -- '*.py' || true)
  if [[ -z "$changed" && -z "$untracked" ]]; then
    exit 0
  fi
fi

cat <<'EOF'
{
  "followup_message": "Python changed. Run layer and test checks: uv run lint-imports; uv run pytest tests/unit tests/integration. If a user flow changed, also run the run-pilot-checks skill."
}
EOF
