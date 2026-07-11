#!/usr/bin/env bash
# handoff-to-hermes.sh — hand the GEO strategy to the local Hermes agent.
#
# Hermes has file tools, so it reads the strategy docs itself once launched in
# this repo. Hermes is configured on DeepSeek (cloud) — fine for the STRATEGY.
# For the moral/legal gray-zone deliberation, use ./grayzone-local.sh instead
# (that one stays entirely on your local uncensored model — never sent to cloud).
#
# Usage:
#   ./handoff-to-hermes.sh                      # default: execute Section E from E0
#   ./handoff-to-hermes.sh "custom task ..."    # override the task
#   ./handoff-to-hermes.sh "" --worktree --skills grandfleet-ops,research
set -euo pipefail
cd "$(dirname "$0")"

TASK="${1:-Read STRATEGY_HERMES_HANDOFF.md and its companions (LITERATURE_REVIEW.md, RESEARCH_FINDINGS.md, PHASE1_STRATEGY_PACKET.md) in this folder. Execute Section E in order, starting with E0. Pressure-test every reasoning-layer (R) claim and flag any you can break. Do NOT act on any GRAY-flagged item until a decision is recorded in GRAYZONE_LOCAL_CHANNEL.md.}"

echo ">> handing the strategy to Hermes in $(pwd)" >&2
echo ">> NOTE: Hermes runs on DeepSeek (cloud). Strategy only — run gray-zone via ./grayzone-local.sh" >&2
exec hermes -z "$TASK" "${@:2}"
