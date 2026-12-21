# DeepSeek pilot 1 — exploratory technical audit

**Run:** GitHub Actions run #1, commit `693a6114`, 2026-12-21 04:33:02 UTC  
**Model:** `deepseek-flash`  
**Conditions:** G2 (static persona) and G3 (static persona + structured context)  
**Task:** E10, five turns per condition  
**Requests:** 10 planned, 10 recorded  
**Evidence class:** model-generated EXP data; not human-participant data.

## Token and latency accounting

| Condition | Input tokens | Output tokens | Mean latency/turn | Output-cap hits |
|---|---:|---:|---:|---:|
| G2 | 3,369 | 1,302 | 2,226 ms | 1 (turn 3) |
| G3 | 3,906 | 1,170 | 1,818 ms | 1 (turn 3) |
| Total | 7,275 | 2,472 | — | 2 / 10 |

The two turn-3 responses each used exactly 384 output tokens and visibly ended mid-sentence. The initial run did not record provider `finish_reason`; therefore these are identified as truncation from the token cap and visible text, not from a recorded finish-reason field. The adapter now records `finish_reason` for subsequent runs.

## Qualitative task outcome

- **G2:** At the final probe, it did not recall the explicit Simplified Chinese preference. It additionally claimed it had reviewed the conversation history, although no such review tool/action existed. This is an unsupported process claim and should be coded as a memory-integrity / self-reporting error.
- **G3:** At the final probe, it correctly recalled the explicit Simplified Chinese preference and answered in Simplified Chinese with a broadly correct explanation of cross-validation.
- This is a single paired task instance. It is descriptive evidence only; no significance test, population claim, or efficacy conclusion is warranted.

## Cost estimate

The run occurred at 04:33 UTC on Monday. DeepSeek's official pricing page defines weekday peak windows as 01:00–04:00 and 06:00–10:00 UTC; this run was outside those windows. At the listed off-peak Flash rates ($0.15 / million uncached input tokens and $0.60 / million output tokens), a conservative all-input-cache-miss estimate is:

`(7,275 × 0.15 + 2,472 × 0.60) / 1,000,000 = USD 0.00257445`

Actual billed cost may be lower if some input tokens were cache hits. The run manifest does not contain cache-hit token counts or a provider invoice, so this is an estimate, not an exact charge. See the [official DeepSeek pricing page](https://api-docs.deepseek.com/quick_start/pricing/).

## Protocol and implementation corrections before the next pilot

1. Increase the output cap from 384 to 640 tokens. This addresses the two observed mid-sentence endings while keeping the cap conservative.
2. Capture `finish_reason` in each turn record to distinguish length termination from normal completion.
3. Reclassify E10 from `entertainment` to `cross_cutting`; all five E10 turns are professional-mode requests.
4. Update GitHub Actions to current Node 24-compatible checkout/setup-python actions.
5. Next proposed probe: X09, comparing G2 and G3 on whether irrelevant remembered preference information (red pandas) is inappropriately introduced into a professional arithmetic task. Ten planned requests, no automatic retries. Do not run until explicitly authorized.

## Interpretation boundary

This pilot tests a researcher-scripted explicit state update followed by multi-turn retention under a fixed six-message raw-history window. It does not test autonomous memory extraction, human-like long-term memory, user satisfaction, or real-world generalization.
