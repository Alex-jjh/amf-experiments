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

**Always run from this directory (`amf-experiments/`):**

### Synthetic (quick smoke test, no LLM calls)
```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
python -m benchmarks.run_experiment --synthetic --provider mock --output runs/smoke-test
```

### LoCoMo single entry (with Bedrock, ~30 min)
```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
RUN_DIR=runs/$(date +%Y-%m-%d_%H%M)_locomo-1entry
mkdir -p $RUN_DIR
python -m benchmarks.run_experiment \
  --data benchmarks/data/locomo-raw/data/locomo10.json \
  --max-entries 1 \
  --provider bedrock \
  --output $RUN_DIR \
  2>&1 | tee $RUN_DIR/experiment.log
```

### Full 10-entry run (~5 hours)
```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
RUN_DIR=runs/$(date +%Y-%m-%d_%H%M)_locomo-full
mkdir -p $RUN_DIR
python -m benchmarks.run_experiment \
  --data benchmarks/data/locomo-raw/data/locomo10.json \
  --provider bedrock \
  --output $RUN_DIR \
  2>&1 | tee $RUN_DIR/experiment.log
```

Results go directly to `runs/` — each run is self-contained with results JSON + log.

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
