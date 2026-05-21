#!/usr/bin/env python3
"""Run STALE contradiction detection evaluation.

Usage:
    python -m benchmarks.stale.run_stale              # Mock data + MockProvider
    python -m benchmarks.stale.run_stale --bedrock    # Mock data + real Bedrock LLM
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

from agent_memory_fabric.core.node import MemoryNode
from agent_memory_fabric.llm.contradiction import detect_contradictions
from agent_memory_fabric.llm.provider import BedrockProvider, MockProvider

from benchmarks.stale.mock_stale import StalePair, generate_mock_stale_pairs


@dataclass
class TDAMetrics:
    """True Detection Accuracy metrics."""
    total: int = 0
    true_positives: int = 0   # correctly detected contradictions
    false_positives: int = 0  # incorrectly flagged non-contradictions
    true_negatives: int = 0   # correctly passed non-contradictions
    false_negatives: int = 0  # missed real contradictions

    @property
    def accuracy(self) -> float:
        return (self.true_positives + self.true_negatives) / self.total if self.total > 0 else 0.0

    @property
    def tpr(self) -> float:
        """True Positive Rate (sensitivity/recall)."""
        pos = self.true_positives + self.false_negatives
        return self.true_positives / pos if pos > 0 else 0.0

    @property
    def fpr(self) -> float:
        """False Positive Rate."""
        neg = self.false_positives + self.true_negatives
        return self.false_positives / neg if neg > 0 else 0.0

    @property
    def tnr(self) -> float:
        """True Negative Rate (specificity)."""
        return 1.0 - self.fpr

    @property
    def fnr(self) -> float:
        """False Negative Rate."""
        return 1.0 - self.tpr

    @property
    def precision(self) -> float:
        denom = self.true_positives + self.false_positives
        return self.true_positives / denom if denom > 0 else 0.0

    @property
    def f1(self) -> float:
        p = self.precision
        r = self.tpr
        return 2 * p * r / (p + r) if (p + r) > 0 else 0.0

    def to_dict(self) -> dict:
        return {
            "total": self.total,
            "accuracy": round(self.accuracy, 4),
            "tpr_sensitivity": round(self.tpr, 4),
            "fpr": round(self.fpr, 4),
            "tnr_specificity": round(self.tnr, 4),
            "fnr": round(self.fnr, 4),
            "precision": round(self.precision, 4),
            "f1": round(self.f1, 4),
            "true_positives": self.true_positives,
            "false_positives": self.false_positives,
            "true_negatives": self.true_negatives,
            "false_negatives": self.false_negatives,
        }


def evaluate_pairs(pairs: list[StalePair], provider) -> TDAMetrics:
    """Evaluate contradiction detection on STALE pairs."""
    metrics = TDAMetrics(total=len(pairs))

    for pair in pairs:
        existing_node = MemoryNode(name="existing", content=pair.old_memory)
        results = detect_contradictions(pair.new_information, [existing_node], provider)

        detected = len(results) > 0

        if pair.is_contradiction and detected:
            metrics.true_positives += 1
        elif pair.is_contradiction and not detected:
            metrics.false_negatives += 1
        elif not pair.is_contradiction and detected:
            metrics.false_positives += 1
        else:
            metrics.true_negatives += 1

    return metrics


def evaluate_by_category(pairs: list[StalePair], provider) -> dict[str, TDAMetrics]:
    """Evaluate per-category metrics."""
    categories: dict[str, list[StalePair]] = {}
    for pair in pairs:
        categories.setdefault(pair.category, []).append(pair)

    results = {}
    for cat, cat_pairs in categories.items():
        results[cat] = evaluate_pairs(cat_pairs, provider)
    return results


def run_full_stale(provider, output_dir: Path, max_samples: int | None = None, enable_cascade: bool = True):
    """Run full STALE benchmark using HuggingFace dataset."""
    from benchmarks.stale.adapter import AMFStaleAdapter

    # Load dataset
    data_path = Path("data/stale/stale_400.json")
    if not data_path.exists():
        print("Dataset not found. Run: python -m benchmarks.stale.download_data")
        return

    dataset = json.loads(data_path.read_text())
    if max_samples:
        dataset = dataset[:max_samples]

    print(f"Running STALE benchmark: {len(dataset)} samples, cascade={'ON' if enable_cascade else 'OFF'}")

    adapter = AMFStaleAdapter(provider=provider, enable_cascade=enable_cascade)
    results = []

    for i, sample in enumerate(dataset):
        print(f"\r  Processing: {i+1}/{len(dataset)} (uid={sample.get('uid', '?')[:8]}...)", end="", flush=True)
        try:
            result = adapter.process_sample(sample)
            results.append(result)
        except Exception as e:
            print(f"\n  Error on sample {i}: {e}")
            results.append({
                "uid": sample.get("uid", "unknown"),
                "target_model_responses": {
                    "dim1_response": "Error",
                    "dim2_response": "Error",
                    "dim3_response": "Error",
                },
            })

    print()

    # Save results
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "stale_amf_responses.json"
    output_file.write_text(json.dumps(results, indent=2))
    print(f"Results saved to: {output_file}")
    print(f"Total: {len(results)} samples processed")
    print(f"\nTo score: use STALE/Evaluation/full_eval_performance.py with this output")


def main():
    parser = argparse.ArgumentParser(description="Run STALE contradiction detection evaluation")
    parser.add_argument("--provider", choices=["mock", "bedrock"], default="mock")
    parser.add_argument("--model", type=str, default=None, help="Bedrock model ID override")
    parser.add_argument("--mode", choices=["mock-pairs", "full"], default="mock-pairs",
                        help="mock-pairs: simple TDA test; full: HuggingFace STALE dataset")
    parser.add_argument("--max-samples", type=int, default=None, help="Limit samples (full mode)")
    parser.add_argument("--enable-cascade", action="store_true", default=True)
    parser.add_argument("--no-cascade", action="store_true", help="Disable cascade reasoning")
    parser.add_argument("--output", type=Path, default=None, help="Output directory")
    args = parser.parse_args()

    # Select provider
    if args.provider == "bedrock":
        model_id = args.model or "anthropic.claude-haiku-4-5-20251001-v1:0"
        print(f"Provider: Bedrock ({model_id})")
        provider = BedrockProvider(model_id=model_id)
    else:
        print("Provider: MockProvider")
        provider = MockProvider(default_response="NO")

    enable_cascade = not args.no_cascade

    if args.mode == "full":
        output_dir = args.output or Path("runs/stale_latest")
        run_full_stale(provider, output_dir, max_samples=args.max_samples, enable_cascade=enable_cascade)
    else:
        # Original mock-pairs mode
        print("=" * 60)
        print("STALE Contradiction Detection Evaluation (Mock Pairs)")
        print("=" * 60)

        pairs = generate_mock_stale_pairs()
        print(f"\nPairs: {len(pairs)} ({sum(1 for p in pairs if p.is_contradiction)} contradictions, "
              f"{sum(1 for p in pairs if not p.is_contradiction)} non-contradictions)")

        overall = evaluate_pairs(pairs, provider)
        print("\n--- Overall Metrics ---")
        for key, val in overall.to_dict().items():
            print(f"  {key:<20}: {val}")

        by_category = evaluate_by_category(pairs, provider)
        print("\n--- Per-Category ---")
        for cat, cat_metrics in sorted(by_category.items()):
            print(f"  [{cat}] (n={cat_metrics.total}): Acc={cat_metrics.accuracy:.4f} TPR={cat_metrics.tpr:.4f}")

        if args.output:
            result_data = {
                "overall": overall.to_dict(),
                "per_category": {cat: m.to_dict() for cat, m in by_category.items()},
            }
            args.output.mkdir(parents=True, exist_ok=True)
            (args.output / "mock_results.json").write_text(json.dumps(result_data, indent=2))

        print(f"\nSUMMARY: Accuracy={overall.accuracy:.1%}  F1={overall.f1:.4f}")


if __name__ == "__main__":
    main()
