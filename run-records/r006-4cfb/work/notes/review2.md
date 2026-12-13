# Review 2 (hostile, fresh)

## 1. Number checks (about 20 checked; most match)
OK: 25/min and 26th=429 (adaption_ratelimit.json); 6/6 tool loops; 14,632/1,469 tokens; AUC 0.71 (=1-0.294), 0.62; 84/293/122; 31+22+31=84 mech; median 841, IQR 173-11,841, 138 gaps, 100 PRs; probe pilot 128 calls, 1.0 (n=16), 0.375 (n=128); 36,000/24 h; Dutta/LIDAR quotes; 81% vs 55%; 497/1,637.

Mismatches:
- "Retry-After 29-60 s" (PROPOSALS s2, RESOURCE_TESTS, log.md). The JSON holds only "29". The "60" is unsupported.
- "the 8 probe calls cost 0.0016 credits". adaption_tests.jsonl shows 4 single calls + 16 burst = 20 calls before that balance read. That is ~0.00008/call, not the 0.0002 that "8 calls" implies. It is also 1.6x the "0.00005/call" tool-loop figure.
- "30 calls" in the tool loop. pilot_toolloop.jsonl has 5+5+5+5+6+5 = 31 steps. Failed first-attempt calls were also billed, and the balance delta 997.997369 -> 997.995862 appears only in PROPOSALS/RESOURCE_TESTS (circular, no raw file). CLAIMS admits "transcript only".
- P1 table says "~4,000-7,000 calls, 3-5 h". P1 text says 3,600-7,200 calls, 2.5-5 h.
- Ledger says Adaption spent 2.00 and s2 says "997.998 now". Both are stale: the tool-loop, 128-call probe and rate-limit pilots came later. The ledger omits them and the first overwritten tool-loop run.
- Ledger lists 2 Sonnet subagents. There are now at least 3 (review1) plus this one.

## 2. Internal inconsistencies
- P1 title and table say "five actors". The question and conditions A-D list four, plus 3 evasive variants. "5 x 4 x 2 x 15 = 600" fits neither. With 7 cells it is 840 episodes, 5,000-10,000 calls, about 3.4-6.7 h. Every call and hour figure is understated.
- The pilot rate does not support the 25/min schedule. Six episodes took 292 s of episode time on 2 workers (~13 calls/min), and the first run hit 429 after 3-4 steps. Sustained 25/min was never shown. Per-call latency of 3-17 s needs 6+ workers, and each 429 costs a 30-60 s stall.
- P1 timing: human median is 841 s with a p90 of 1.5M s (18 days). That cannot run in real time, so the clock must be virtual. The proposal never says so. If it is virtual, "timing separates A from C" is true by construction. If it is real, it measures API latency and rate-limit sleeps. This is the core validity issue.
- The latency pilot measures the gap to the next user event of any type. Those include `closed`, `merged` and `ready_for_review`, not steering follow-ups. It samples three offsets of ~1,000 events each, so gaps are truncated. It is a weak basis for "human timing is not invented" and for the P1+P2 hybrid.
- P4: "2k-6k chain records" against a 3-4 h call budget (4,500-6,000 calls) is impossible at depth 3, where one record costs 4+ calls plus probes. The probe pilot shows 100% at 8 probes and 37.5% at 1, but 2 and 4 probes were never run. "Informative regime is 1-3 probes" is therefore unsupported, and the pooled 37.5% mixes two Gemma siblings.
- Q8 says "never exceed 250 credits in total". P4 uses a 150 cap and the ledger cap is 30. Three different caps.
- Actor-type mapping: P1 maps A (a benign prompted agent on a timer) to "types 1/3". Types 1 and 3 are rogue or misaligned, so that is a stretch (P5 admits the same). B has no type. Types 2 and 4 are uncovered but not said to be.

## 3. Operator-facing gaps and rule risks
- No comparison column for cost to the operator's time. The summary table lacks the "if it fails, what do I still have" fallback.
- The operator's brief says Adaption credits are the main resource. The proposals say only AutoScientist can spend them. That is honest but buried in s1, and it is not framed as a decision.
- P2 asks Track 3 for a JSONL mapped to actor types with confidence <0.5. Track 3 needs no data, and labelling real humans' sessions with agent types is padding and a pseudonymisation risk.
- P4 Kaggle Benchmarks is "only for evaluating/comparing models". Using it as chain components is arguable. P4's GPU "weights not released" is fine. P3's PyPI watcher "keep running" risks the "ask before scanning" rule. Mark it as needing organiser approval or cut it.
- P1 and P5 both include injection or replication-rehearsal harnesses. The dual-use handling is stated, which is fine.
- Padding: the s3 history list (8 items), the P4 AutoScientist arm, the Claude weekly-point estimates, and the "How a more capable agent defeats it" text repeated per proposal. These are over 15 minutes of reading (about 6,000 words).

## 4. Top 5 fixes
1. Define P1's condition count (4 or 5 plus evasions), then recompute episodes, calls and hours once. Use the same numbers in the table and the text.
2. State in P1 whether the clock is virtual or real. Admit the positive control is then trivial and say what is actually tested.
3. Correct the rate-limit and pilot facts: drop "60", change 8 probes to 20 calls, change 30 calls to 31 and include the failed runs. Add a throughput figure measured at 25/min, or label 5 h as an upper-bound ideal.
4. Update the ledger for all pilots and subagents. Unify the credit caps (30/150/250).
5. Cut P2's actor-type JSONL and P3's watcher. Add a type-coverage line per proposal. Add 2 and 4 probes to the P4 pilot before claiming a regime. Make the hybrid with P2's latency conditional, because the gap definition is weak.
