# Experiment Run: 2026-05-21 (First Valid Run)

## Parameters
- Data: locomo10.json, max_entries=1
- Provider: bedrock (Claude Haiku)
- time_gap: 72h (default)
- Lifecycle: half_life=14d, forget_threshold=0.1, min_inactive_days=14

## Results Summary

| Metric | Flat | Decay | Lifecycle | Semantic |
|--------|------|-------|-----------|----------|
| QA Accuracy | 0.196 | 0.206 | 0.116 | 0.065 |
| Precision@5 | 0.094 | 0.097 | 0.067 | 0.029 |
| Recall@5 | 0.438 | 0.454 | 0.313 | 0.136 |
| SIR | 0.053 | 0.044 | **0.0** | **0.0** |
| Memory Size | 419 | 419 | 343 | 150 |

## Key Findings
1. **SIR = 0 for lifecycle conditions** — core hypothesis validated (stale memories eliminated)
2. **QA accuracy drops** — lifecycle archived too aggressively (76 of 419 nodes)
3. **Semantic over-archives** — contradiction detection too aggressive (269 of 419 archived)
4. **Decay slightly beats Flat** — power-law recency ranking helps

## Root Causes Identified
- half_life_days=14 too short for 57-day experiment span
- min_inactive_days=14 archives anything older than 2 weeks
- Semantic condition's contradiction detection hits random nodes (B6 residual)

## Action Taken
- Parameters tuned: half_life→30d, threshold→0.05, min_inactive→30d
- Next run expected to reduce archival to only truly stale nodes

## Lessons Learned
- CortexGraph uses threshold=0.05 (not 0.1)
- Quick Desktop uses 30-day halflife for trim scoring
- No production system auto-archives as aggressively as our first run did
