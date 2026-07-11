#!/usr/bin/env bash
# grayzone-local.sh — deliberate a moral/legal gray-zone item on a LOCAL model ONLY.
#
# Feeds GRAYZONE_LOCAL_CHANNEL.md to LM Studio's local OpenAI-compatible server.
# Nothing leaves this machine — this is the whole point (do NOT route these
# deliberations through Hermes, which is on DeepSeek/cloud).
#
# Default model: 35B uncensored. Override with GRAYZONE_MODEL=...
# Usage:
#   ./grayzone-local.sh 1            # deliberate register item #1
#   ./grayzone-local.sh "paying a directory for placement"   # free-text tactic
#   GRAYZONE_MODEL=qwythos-9b-claude-mythos-5-1m-uncensored-heretic ./grayzone-local.sh 3
set -euo pipefail
cd "$(dirname "$0")"

MODEL="${GRAYZONE_MODEL:-qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive}"
API="${LMS_API:-http://localhost:1234/v1}"
LMS="$HOME/.lmstudio/bin/lms"
FILE="GRAYZONE_LOCAL_CHANNEL.md"

case "${1:-}" in
  1) TACTIC="Item 1 — Aggressive earned-media / third-party seeding";;
  2) TACTIC="Item 2 — Automated querying of AI engines to measure Share-of-Answer";;
  3) TACTIC="Item 3 — AI-generated content at scale";;
  4) TACTIC="Item 4 — Commissioned statistics / original studies as citation bait";;
  5) TACTIC="Item 5 — Competitor-comparison content";;
  6) TACTIC="Item 6 — Scraping / storing competitor + business data";;
  "") echo "Usage: $0 <1-6 | \"tactic description\">"; echo "Register items:"; grep -nE '^### [0-9]' "$FILE"; exit 1;;
  *) TACTIC="$1";;
esac

# 1) local server up?
if ! curl -s "$API/models" >/dev/null 2>&1; then
  echo ">> LM Studio server not up — starting it..." >&2
  "$LMS" server start >/dev/null 2>&1 || { echo "Run manually: lms server start"; exit 1; }
  sleep 2
fi
# 2) 35B model available? (JIT-load if the server doesn't already list it)
if ! curl -s "$API/models" | grep -q "$MODEL"; then
  echo ">> loading $MODEL (35B — first load can take a minute)..." >&2
  "$LMS" load "$MODEL" >/dev/null 2>&1 || true
fi

echo ">> deliberating LOCALLY on: $MODEL" >&2
echo ">> tactic: $TACTIC" >&2

python3 - "$MODEL" "$TACTIC" "$FILE" <<'PY' \
  | curl -s "$API/chat/completions" -H "Content-Type: application/json" -d @- \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['choices'][0]['message']['content'])"
import json, sys
model, tactic, path = sys.argv[1], sys.argv[2], sys.argv[3]
channel = open(path).read()
system = (
    "You are strategy counsel-in-reasoning (NOT a lawyer). Stay strictly within the law; "
    "do not help me deceive anyone or fabricate anything; do not draft deceptive content. "
    "Use the following deliberation channel as your framework:\n\n" + channel
)
user = (
    f"Run the Deliberation Prompt for: {tactic}\n\n"
    "Work through, in order: (1) LEGAL FRAME — name the specific rules/standards that apply "
    "and flag every point that needs a real attorney; (2) ETHICS FRAME — deception / "
    "transparency / reversibility tests; (3) RISK vs REWARD; (4) THREE OPTIONS "
    "(conservative / moderate / aggressive, each staying on the right side of every line); "
    "(5) RECOMMENDATION + the one condition that would change it. "
    "Then STOP and ask me to record my decision. Do not draft any deceptive content."
)
print(json.dumps({
    "model": model,
    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    "temperature": 0.5, "max_tokens": -1, "stream": False,
}))
PY
