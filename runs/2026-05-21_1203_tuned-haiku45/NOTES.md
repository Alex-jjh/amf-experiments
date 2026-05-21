# Experiment Run: 2026-05-21 12:03 (Tuned Parameters + Haiku 4.5)

## Parameters
- Data: locomo10.json, max_entries=1 (19 sessions, 199 questions)
- Provider: bedrock (Claude Haiku 4.5)
- time_gap: 72h (default)
- Lifecycle: half_life=30d, forget_threshold=0.05, min_inactive_days=30

## Results Comparison with Previous Run

| Metric | Flat | Decay | Lifecycle (now) | Lifecycle (prev) | Δ |
|--------|------|-------|-----------------|------------------|---|
| QA Accuracy | 0.196 | 0.206 | 0.161 | 0.116 | +39% |
| SIR | 0.053 | 0.044 | 0.014 | 0.0 | +0.014 |
| Memory Size | 419 | 419 | 419 | 343 | +76 (no archiving) |

## Key Findings
1. New params completely stopped over-archiving (memory_size back to 419)
2. QA improved significantly (0.116 → 0.161) but still below flat (0.196)
3. SIR now 0.014 (not 0) — some stale memories leak through because nothing is archived
4. Semantic = Lifecycle (identical numbers) — Haiku 4.5 too conservative on contradiction detection

## Root Cause
- min_inactive_days=30 is too high for 57-day experiment span
- With 72h session gaps, earliest session is 54 days ago, but decay at 30d halflife = 0.5^(54/30) ≈ 0.29 > 0.05 threshold
- So NOTHING gets archived (need decay to drop below 0.05)

## Next Steps
- Try min_inactive_days=21 (allow archiving for 21+ day old stale nodes)
- Or lower half_life to 21d so decay reaches 0.05 faster
- For semantic: try Sonnet 4 for better contradiction detection
- Consider: the real fix is the Promotion predicate — promote frequently-accessed old memories to DECIDED (protected from decay), let truly unused ones archive naturally
