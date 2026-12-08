#!/usr/bin/env bash
# Copy the agents and /consult into a project (default) or your user config (--user),
# and the shared kit (references, deck builder, example) into ~/.claude/consulting-army.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
if [[ "${1:-}" == "--user" ]]; then DEST="$HOME/.claude"; else DEST="${1:-.}/.claude"; fi
mkdir -p "$DEST/agents" "$DEST/commands"
cp "$HERE"/agents/*.md "$DEST/agents/"
cp "$HERE"/commands/*.md "$DEST/commands/"
KIT="$HOME/.claude/consulting-army"
mkdir -p "$KIT/reference" "$KIT/examples"
cp "$HERE"/reference/*.md "$KIT/reference/"
cp "$HERE"/scripts/build_deck.py "$KIT/"
cp "$HERE"/examples/sample-deck.json "$KIT/examples/"
python3 -m pip install -q python-pptx 2>/dev/null || python -m pip install -q python-pptx || echo "Install python-pptx manually: pip install python-pptx"
echo "Installed 5 agents and /consult into $DEST; kit in $KIT"
