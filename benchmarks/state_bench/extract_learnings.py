"""Extract learnings from STATE-Bench train trajectories into AMF vault.

Run this BEFORE evaluation to build the memory corpus.

Usage:
    python -m benchmarks.state_bench.extract_learnings \
        --trajectories-dir <path-to-STATE-Bench>/datasets/train_task_trajectories \
        --domain travel \
        --vault-path data/state_bench_vault
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def extract_domain(trajectories_dir: Path, domain: str, vault_path: Path):
    """Process all train trajectories for a domain into AMF memories."""
    from agent_memory_fabric import AMFOrchestrator

    domain_dir = trajectories_dir / domain
    if not domain_dir.exists():
        print(f"Error: {domain_dir} not found")
        return

    trajectory_files = sorted(domain_dir.glob("*.json"))
    print(f"Found {len(trajectory_files)} trajectories for domain '{domain}'")

    amf = AMFOrchestrator(vault_path=str(vault_path / domain))

    for i, traj_file in enumerate(trajectory_files):
        traj = json.loads(traj_file.read_text())
        print(f"\r  Processing {i+1}/{len(trajectory_files)}: {traj_file.name}", end="", flush=True)

        # Extract conversation turns from trajectory
        messages = traj.get("messages", traj.get("turns", []))
        for msg in messages:
            role = msg.get("role", "")
            content = msg.get("content", "")
            if not content:
                continue

            has_tool = "tool_calls" in msg or msg.get("role") == "tool"
            if role == "user":
                amf.on_user_message(content, has_tool_calls=has_tool)
            elif role == "assistant":
                amf.on_assistant_message(content, has_tool_calls=has_tool)

        amf.on_session_end()

    print(f"\n  Done. Vault at: {vault_path / domain}")
    nodes = amf.engine.list_nodes()
    print(f"  Total memories extracted: {len(nodes)}")


def main():
    parser = argparse.ArgumentParser(description="Extract STATE-Bench learnings into AMF")
    parser.add_argument("--trajectories-dir", type=Path, required=True)
    parser.add_argument("--domain", choices=["travel", "customer_support", "shopping_assistant"], required=True)
    parser.add_argument("--vault-path", type=Path, default=Path("data/state_bench_vault"))
    args = parser.parse_args()

    extract_domain(args.trajectories_dir, args.domain, args.vault_path)


if __name__ == "__main__":
    main()
