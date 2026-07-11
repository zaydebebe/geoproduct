#!/usr/bin/env bash
# hermes-local.sh — run the full Hermes agent on a LOCAL model (LM Studio),
# NOT on DeepSeek/cloud. LM Studio is a first-class Hermes provider, so this
# needs no config changes — it just pins --provider lmstudio + the 35B model.
# Everything (prompt, tool calls, reasoning) stays on this machine.
#
# Requires the local server + model:  lms server start   (auto-attempted below)
# Usage:
#   ./hermes-local.sh                                  # default task on 35B
#   ./hermes-local.sh "deliberate GRAYZONE item 1"     # gray-zone via Hermes, locally
#   HERMES_LOCAL_MODEL=qwythos-9b-claude-mythos-5-1m-uncensored-heretic ./hermes-local.sh "..."
set -euo pipefail
cd "$(dirname "$0")"

MODEL="${HERMES_LOCAL_MODEL:-qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive}"
LMS="$HOME/.lmstudio/bin/lms"
API="${LMS_API:-http://127.0.0.1:1234/v1}"
TASK="${1:-Read STRATEGY_HERMES_HANDOFF.md in this folder and continue the work from Section E.}"

curl -s "$API/models" >/dev/null 2>&1 || { echo ">> starting LM Studio server..." >&2; "$LMS" server start >/dev/null 2>&1 || true; sleep 2; }
curl -s "$API/models" | grep -q "$MODEL" || { echo ">> loading $MODEL (35B — first load can take a minute)..." >&2; "$LMS" load "$MODEL" >/dev/null 2>&1 || true; }

echo ">> Hermes on LOCAL model: $MODEL  (via lmstudio — nothing sent to cloud)" >&2
exec hermes --provider lmstudio -m "$MODEL" -z "$TASK" "${@:2}"
