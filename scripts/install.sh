#!/usr/bin/env bash
# Install the OCA skills for the agents that read ~/.agents/skills (Codex,
# OpenCode, GitHub Copilot, Cursor, Gemini CLI...). Claude Code uses the
# plugin instead: see the README.
#   scripts/install.sh                  -> ~/.agents (all your projects)
#   scripts/install.sh --project DIR    -> DIR/.agents (one project)
# It copies skills/<name> to <base>/skills/<name> and references/ to
# <base>/references/, so the links ../../references/<file>.md still resolve.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
base="$HOME/.agents"
if [[ "${1:-}" == "--project" ]]; then
  [[ -n "${2:-}" ]] || { echo "usage: $0 [--project DIR]" >&2; exit 2; }
  base="$2/.agents"
elif [[ -n "${1:-}" ]]; then
  echo "usage: $0 [--project DIR]" >&2
  exit 2
fi

mkdir -p "$base/skills"
for dir in "$here"/skills/*/; do
  name="$(basename "$dir")"
  rm -rf "${base:?}/skills/$name"
  cp -r "$dir" "$base/skills/$name"
  echo "installed $name -> $base/skills/$name"
done
if [[ -d "$here/references" ]]; then
  mkdir -p "$base/references"
  cp -r "$here/references/." "$base/references/"
  echo "installed references -> $base/references"
fi
echo "Open a new session of your agent to load the skills."
