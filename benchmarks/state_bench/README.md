# STATE-Bench Integration

**Paper**: Microsoft "Stateful Agent Task Evaluation Benchmark"
**GitHub**: https://github.com/microsoft/STATE-Bench
**Runbook**: https://github.com/microsoft/STATE-Bench/blob/main/RUN_BENCHMARK.md

## What It Tests

Whether memory improves agent task completion on enterprise tasks (travel, support, shopping).

## Prerequisites

- Python 3.12+
- GPT-5.1 Azure OpenAI deployment (locked evaluation model)
- `uv` package manager

## How to Run

```bash
cd ~/workspace/agent-memory-project/amf-experiments/benchmarks/state_bench/
# 1. Clone STATE-Bench
git clone https://github.com/microsoft/STATE-Bench.git repo
cd repo && uv sync && cp .env.example .env
# 2. Fill .env with GPT-5.1 credentials
# 3. Run with AMF as memory backend
uv run python -m state_bench.scripts.run_batch \
  --domain travel \
  --agent-class AMFMemoryAgent \
  --agent-model-name gpt-5.1 \
  --agent-model-reasoning-level medium \
  --num-runs 5 \
  --retrieve-learnings-top-k 3 \
  --num-workers 5 \
  --output-dir ../../runs/state_bench_travel/
```

Results go to `runs/state_bench_<domain>/`.
