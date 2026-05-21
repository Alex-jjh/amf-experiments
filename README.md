# AMF Experiments

Experiment harness for [Agent Memory Fabric](../agent-memory-fabric/) — Paper 1 ablation studies.

## Setup

```bash
cd amf-experiments/
python -m venv .venv
source .venv/bin/activate
pip install -e "../agent-memory-fabric[full]"
pip install -e "."
```

## Running Experiments

### Synthetic (quick smoke test, no LLM calls)
```bash
python -m benchmarks.run_experiment --synthetic --provider mock --output results/
```

### LoCoMo (full experiment with Bedrock)
```bash
python -m benchmarks.run_experiment \
  --data benchmarks/data/locomo-raw/data/locomo10.json \
  --max-entries 1 \
  --provider bedrock \
  --output results/ \
  2>&1 | tee experiment_output.log
```

### Full 10-entry run
```bash
python -m benchmarks.run_experiment \
  --data benchmarks/data/locomo-raw/data/locomo10.json \
  --provider bedrock \
  --output results/
```

## Four Conditions

| Condition | Description |
|-----------|-------------|
| `flat` | No decay, no lifecycle. Naive append-only. |
| `continuous_decay` | Power-law decay affects ranking but no state transitions. |
| `lifecycle` | Discrete state machine (Active→Decided→Archived→Expired). |
| `semantic_lifecycle` | Lifecycle + LLM contradiction detection for semantic archival. |

## Parameters (tuned from reference systems)

- `half_life_days = 30` (from Quick Desktop's 30-day trim halflife)
- `forget_threshold = 0.05` (from CortexGraph's 5% floor)
- `min_inactive_days = 30` (30 days inactivity before archival eligible)
