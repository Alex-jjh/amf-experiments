# AMF Experiments

Experiment harness for [Agent Memory Fabric](../agent-memory-fabric/).

## Structure

```
amf-experiments/
├── benchmarks/
│   ├── locomo/         # LoCoMo: 4-condition lifecycle ablation
│   ├── stale/          # STALE: implicit conflict detection
│   └── state_bench/    # STATE-Bench: agentic memory for enterprise tasks
├── runs/               # All experiment results (permanent log)
│   ├── locomo_*/       # LoCoMo runs
│   ├── stale_*/        # STALE runs
│   └── state_bench_*/  # STATE-Bench runs
├── docs/               # Research documentation
└── pyproject.toml
```

## Running Experiments

### LoCoMo (lifecycle ablation, ~30 min with 1 entry)

```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
RUN_DIR=runs/locomo_$(date +%Y-%m-%d_%H%M)
mkdir -p $RUN_DIR
python -m benchmarks.locomo.run_experiment \
  --data benchmarks/locomo/data/locomo-raw/data/locomo10.json \
  --max-entries 1 \
  --provider bedrock \
  --output $RUN_DIR \
  2>&1 | tee $RUN_DIR/experiment.log
```

### STALE (conflict detection)

```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
pip install datasets  # first time only
python -m benchmarks.stale.download_data
RUN_DIR=runs/stale_$(date +%Y-%m-%d_%H%M)
mkdir -p $RUN_DIR
python -m benchmarks.stale.run_stale --provider bedrock --output $RUN_DIR 2>&1 | tee $RUN_DIR/experiment.log
```

### STATE-Bench (enterprise tasks, requires GPT-5.1)

See `benchmarks/state_bench/README.md` for full setup.

## Setup

```bash
cd ~/workspace/agent-memory-project/amf-experiments/
python -m venv .venv
source .venv/bin/activate
pip install -e "../agent-memory-fabric[full]"
pip install -e "."
```
