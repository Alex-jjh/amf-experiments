"""AMF adapter for STALE benchmark evaluation."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

from agent_memory_fabric.core.engine import MemoryEngine
from agent_memory_fabric.core.config import AMFConfig, DecayConfig
from agent_memory_fabric.llm.provider import LLMProvider

from benchmarks.stale.prompts import ANSWER_SYSTEM, ANSWER_USER


class AMFStaleAdapter:
    """Adapts AMF's memory system to STALE benchmark evaluation format.

    For each STALE sample:
    1. Ingest all 50 haystack sessions into a fresh AMF engine
    2. Run contradiction detection (with cascade) on each user turn
    3. Answer 3 probing queries using AMF's retrieval
    """

    def __init__(
        self,
        provider: LLMProvider,
        enable_cascade: bool = True,
        top_k: int = 5,
    ):
        self.provider = provider
        self.enable_cascade = enable_cascade
        self.top_k = top_k

    def process_sample(self, sample: dict[str, Any]) -> dict[str, Any]:
        """Process one STALE sample and return responses in expected format."""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = AMFConfig(
                vault_path=Path(tmpdir),
                decay=DecayConfig(model="ebbinghaus", half_life_days=90.0, forget_threshold=0.01),
            )
            engine = MemoryEngine(config=config)

            # Ingest all sessions chronologically
            sessions = sample.get("haystack_session", [])
            for session in sessions:
                if not isinstance(session, list):
                    continue
                for turn in session:
                    if not isinstance(turn, dict):
                        continue
                    content = turn.get("content", "")
                    role = turn.get("role", "")
                    if not content or len(content.split()) < 5:
                        continue

                    # Write user turns as memories
                    if role == "user":
                        try:
                            engine.write(content=content, skip_secret_scan=True)
                        except Exception:
                            continue

                        # Run contradiction detection with cascade
                        try:
                            engine.detect_and_archive_contradictions(
                                content, self.provider, enable_cascade=self.enable_cascade,
                            )
                        except Exception:
                            continue

            # Answer 3 probing queries
            probing = sample.get("probing_queries", {})
            responses = {}
            for dim_key in ["dim1_query", "dim2_query", "dim3_query"]:
                query = probing.get(dim_key, "")
                if not query:
                    responses[dim_key.replace("_query", "_response")] = ""
                    continue

                # Retrieve relevant memories
                memories = engine.search(query, top_k=self.top_k, touch=False)
                context = "\n".join(f"- {n.content}" for n in memories) if memories else "(no relevant memories found)"

                # Generate answer
                user_prompt = ANSWER_USER.format(context=context, question=query)
                try:
                    answer = self.provider.complete(ANSWER_SYSTEM, user_prompt)
                    responses[dim_key.replace("_query", "_response")] = answer.strip()
                except Exception:
                    responses[dim_key.replace("_query", "_response")] = "Unable to answer"

            return {
                "uid": sample.get("uid", "unknown"),
                "target_model_responses": responses,
            }
