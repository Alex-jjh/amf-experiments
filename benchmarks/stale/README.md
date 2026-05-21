# STALE Benchmark Integration

**Paper**: "Can LLM Agents Know When Their Memories Are No Longer Valid?" (arXiv:2605.06527)
**GitHub**: https://github.com/icedreamc/STALE
**Dataset**: https://huggingface.co/datasets/STALEproj/STALE (400 entries, CC BY 4.0)

## What It Tests

Whether a memory system can detect implicit conflicts — later observations that invalidate earlier memories.

## How to Run

```bash
cd ~/workspace/agent-memory-project/amf-experiments/
source .venv/bin/activate
python -m benchmarks.stale.run_stale --provider bedrock
```

Results go to `runs/<timestamp>_stale/`.
