# LOOP SPEC — GEO Efficacy Test (Grand Fleet)

*Produced via loop-architect. Closed, single-agent, scheduled. Thresholds grounded in the systematic review + measured competitor data. This is the signed-off contract the builder executes against.*

## §1 GOAL & DONE
- **Job:** Detect whether Grand Fleet's AI Share-of-Answer (SoA) rises after the GEO work, and flag — with evidence — whether the method is **working**, **succeeding**, or should be **killed**.
- **DONE (checkable by a fresh agent):**
  - **Working** = SoA ≥ **2/10 on real ChatGPT**, sustained across **2 consecutive monthly checks**.
  - **Success** = SoA ≥ **5/10 on real ChatGPT** (mid-tier incumbent parity).
  - **Kill** = SoA still **0/10 on real ChatGPT 60 days after** optimized pages deployed + off-site (GBP/BBB/Birdeye) done.
- **Proof artifact:** appended row in `TEST_LOOP_LOG.md` — date, engine, SoA (X/10), delta vs. the immutable 0/10 baseline, leaderboard, verdict.
- *Research basis:* citation shares are volatile (require sustained); ~11% cross-engine overlap (per-engine); competitor SoA clusters at 5 (mid) / 8–9 (top).

## §2 SCALE & SHAPE
- **Single agent** (focused measure→compare→verdict; context fits).
- **Closed loop** (fixed path: run 10 queries → compare to baseline/thresholds → log → verdict). Normal budget.

## §3 TRIGGER & CADENCE
- **/loop** (cadence re-runs), NOT /goal. Run in **Hermes cron**.
- **Proxy (local 9B): weekly** — cheap early-warning only.
- **Real ChatGPT: monthly** — human-gated (loop pings the operator to paste the prompt; ChatGPT has no API here). Optional upgrade: wire Perplexity API for a fully-automated real check.

## §4 CONTEXT & GUARDRAILS
- **Reads each run:** `E0_FLEET_BASELINE.md` (immutable baseline + thresholds), the 10 queries, `run_e0_baseline.py`.
- **NEVER (the anti-gaming rules — the reason this loop is trustworthy):**
  - Never change the 10 queries, the 0/10 baseline, or the "appears" match logic to inflate SoA.
  - Never fabricate a measurement or a competitor.
  - Never modify grandfleets.org or any production system; never auto-deploy.
  - Never contact drivers/customers; never touch Stripe (livery-compliance bright lines).
  - Read-only except **appending** to `TEST_LOOP_LOG.md`.

## §5 PLUMBING (EXECUTE + VERIFY)
- **Verify each iteration (mechanical, not "agent decides"):**
  1. Measurement ran cleanly (10 queries, 0 errors).
  2. **Integrity check:** SHA-256 of the query set + baseline + match function in `answer_engine.py` is unchanged vs. a locked manifest. If it changed → HALT + escalate (someone weakened the test).
  3. Verdict = mechanical compare of SoA to the fixed thresholds.
- **Maker ≠ checker:** the measurement agent produces the number; **codex** (separate) audits the code for gameability/bias; the verdict is a threshold compare, never a judgment call.
- **Tools:** LM Studio (local proxy), filesystem (`TEST_LOOP_LOG.md`), Hermes cron. (Real-engine step is human-gated.)

## §6 BUDGET & ESCALATION
- **Ceiling/run:** proxy is local (≈$0), max **45 min wall-clock**; abort + log on timeout. Verdict/analysis step: minimal cloud tokens.
- **Ceiling/week:** 1 proxy run + (monthly) 1 real check. Bounded.
- **On failure:** 2 consecutive measurement errors → stop + notify operator (Telegram via Hermes). Do **not** silently report 0.
- **On kill-date at 0/10:** stop the loop + escalate the **KILL verdict** to the operator with the evidence.

## Readiness gate — all YES
- [x] Done is checkable (numeric thresholds vs. immutable baseline).
- [x] Real VERIFY stage (clean-run + integrity-hash + threshold compare).
- [x] Checker ≠ maker (codex audits; verdict is mechanical).
- [x] Hard stop (45-min wall-clock; 60-day kill date).
- [x] Memory outside conversation (`TEST_LOOP_LOG.md` + locked manifest + baseline).
- [x] Blast radius bounded (read-only measurement; append-only log).
- [x] Closed loop.

**The line that matters:** this loop exists to keep you honest, not to let you stop watching. It measures and reports; it never decides the business is winning. You read the log and make the call.
