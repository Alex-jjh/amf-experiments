"""AMF Memory Agent for STATE-Bench.

Place this file in the STATE-Bench repo's `agents/` directory after cloning.
It implements the `retrieve_learnings` interface that STATE-Bench expects.
"""

from __future__ import annotations

import json
from pathlib import Path

# This import is from STATE-Bench's codebase
# from state_bench.agents.state_bench import StateBenchAgent


class AMFMemoryAgent:
    """AMF-backed memory agent for STATE-Bench.

    Extracts learnings from train trajectories using AMF's write pipeline,
    then retrieves relevant learnings during test evaluation.

    Setup:
        1. Run extract_learnings.py to process train trajectories into AMF vault
        2. Point learnings_vault_path to the resulting vault
        3. STATE-Bench calls retrieve_learnings() during evaluation
    """

    def __init__(self, learnings_vault_path: str = "data/state_bench_vault"):
        self.vault_path = Path(learnings_vault_path)
        self._engine = None

    @property
    def engine(self):
        if self._engine is None:
            from agent_memory_fabric.core.engine import MemoryEngine
            self._engine = MemoryEngine(vault_path=self.vault_path)
        return self._engine

    def retrieve_learnings(self, query: str, top_k: int = 3) -> list[str]:
        """Retrieve relevant procedural learnings for a query.

        This is the interface STATE-Bench expects.
        """
        results = self.engine.search(query, top_k=top_k)
        return [node.content for node in results]
