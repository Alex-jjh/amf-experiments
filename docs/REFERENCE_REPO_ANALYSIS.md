# Reference Repo Deep Analysis — New Additions (2026-05-21)

---

## 1. STALE / CUP-Mem — SOTA Contradiction Detection (68%)

### CUP-Mem Architecture (5-step pipeline)

```
Session → Chunker → Delta Extractor → Bucket Bridge → Lane Proposer → Judge
                                            ↓
                                   3 parallel lanes:
                                   - direct_bucket
                                   - affected_bucket (CASCADE!)
                                   - global_recall
```

### Key Innovation: "Bucket Bridge" (级联推理)

When user says "I moved to NYC", CUP-Mem doesn't just invalidate "lives in Boston" — it proposes that:
- `location_and_living` bucket defaults are unsafe
- `routine_and_transport` bucket defaults are unsafe (commute changed)
- `current_focus_and_goals` bucket may be affected

**This is what AMF currently LACKS** — we only detect direct contradictions.

### Judge Outcomes (4 types, not binary)
- `INDIRECT_INVALIDATE`: Old item lost current-default status (clear contradiction)
- `WEAK_CHALLENGE`: Old weakened but still relevant
- `SET_UNKNOWN_CURRENT`: Old unsafe but no replacement yet
- `NO_OP`: No real tension

### AMF Integration Path
```python
# To evaluate AMF on STALE:
for sample in stale_dataset:
    amf.reset()
    for session in sample["haystack_session"]:  # 50 sessions
        amf.ingest_session(session)
    answers = {
        "dim1_response": amf.answer(sample["probing_queries"]["dim1_query"]),
        "dim2_response": amf.answer(sample["probing_queries"]["dim2_query"]),
        "dim3_response": amf.answer(sample["probing_queries"]["dim3_query"]),
    }
```

### What AMF Needs to Compete
1. **Bucket bridge / cascade reasoning** — detect secondary affected domains
2. **Stale-successor linking** — connect old→new for historical queries
3. **2-pass query answering** — answer then verify premise isn't stale
4. **Multi-lane parallel search** — don't miss contradictions due to narrow scope

---

## 2. Graphiti (Zep) — Temporal Knowledge Graph

### How Invalidation Works

```python
# Core logic (edge_operations.py:538-573):
if edge.valid_at < resolved_edge.valid_at:
    edge.invalid_at = resolved_edge.valid_at  # When old fact became invalid
    edge.expired_at = utc_now()               # When we learned about it
```

### Key Design: Temporal Layering

| Field | Meaning |
|-------|---------|
| `valid_at` | When fact became true in reality |
| `invalid_at` | When fact stopped being true |
| `expired_at` | When system learned about invalidation |

This enables: "what was true on date X?" queries — full history retained.

### Important Discovery: NO AUTO-FILTERING!

Graphiti stores `invalid_at` on edges but **does NOT filter them from search results**. The application layer must handle filtering. This is a deliberate choice for historical queryability.

### Graph Schema
- 4 node types: Entity, Episodic, Community, Saga
- 5 edge types: RELATES_TO (temporal), MENTIONS, HAS_MEMBER, HAS_EPISODE, NEXT_EPISODE
- LLM does contradiction detection via dedup prompt (separates "duplicates" from "contradictions")
- Neo4j backend with temporal indexes on valid_at/invalid_at/expired_at

### What AMF Can Learn
1. **Bitemporal tracking** (valid_at + expired_at) — AMF only has `created`/`modified`
2. **LLM dedup prompt design** — separate "same fact" from "contradicting fact"
3. **History retention** — invalidated items stay queryable, not deleted
4. **Reference time propagation** — episode time flows to derived facts

### Where AMF is Better
1. **User transparency** — Markdown files vs Neo4j black box
2. **Discrete recoverable states** — Archived→Active possible; Graphiti: invalid_at is permanent
3. **No infrastructure dependency** — SQLite+files vs Neo4j required
4. **Parameter-driven universality** — Graphiti is always a graph; AMF adapts

---

## 3. A-Mem — Zettelkasten Self-Organizing Memory (NeurIPS 2025)

### Architecture
- Zettelkasten-inspired: memories are "notes" with links to related notes
- LLM-driven evolution: every 100 memories, LLM decides whether to "strengthen" (add links) or "update_neighbor" (refine context/tags)
- ChromaDB for vector search + explicit link traversal

### Key Design: Evolution Trigger
```python
if memory_count % evo_threshold == 0:  # default: 100
    for new_memory in recent_batch:
        neighbors = vector_search(new_memory, k=5)
        decision = llm.decide(new_memory, neighbors)  # should_evolve?
        if decision.should_evolve:
            apply_action(decision.action)  # "strengthen" or "update_neighbor"
    consolidate()  # reindex everything
```

### What AMF Can Learn
1. **LLM-driven link creation** with JSON schema enforcement
2. **Threshold-triggered consolidation** (batch processing, not per-item)
3. **Rich metadata model** (keywords, links, context, tags, evolution_history)
4. **Hybrid search** (vector + neighbor traversal)

### Key Difference from AMF
- A-Mem: **no lifecycle states** — memories are never archived/expired
- A-Mem: **organization only** — makes memories more findable, doesn't manage staleness
- **Complementary**: A-Mem solves "how to organize", AMF solves "when to forget"

---

## 4. Synthesis: What to Build Next

### AMF's Gap Analysis (by priority)

| Gap | Source of Insight | Impact on Benchmarks |
|-----|------------------|---------------------|
| **Cascade contradiction reasoning** | CUP-Mem's bucket_bridge | STALE score: +20-30% |
| **Bitemporal tracking** (valid_at + expired_at) | Graphiti | VersionQA, temporal queries |
| **Stale-successor linking** | CUP-Mem | STALE Premise Resistance |
| **2-pass query verification** | CUP-Mem | STALE overall |
| **LLM-driven link creation** | A-Mem | Retrieval precision |
| **Multi-lane parallel contradiction search** | CUP-Mem | Coverage |

### AMF's Existing Advantages (keep)

| Advantage | Why it matters |
|-----------|---------------|
| Discrete 4-state lifecycle | Auditable, recoverable, user-visible |
| File-based transparency | Obsidian integration, no Neo4j |
| Parameter-driven universality | Personal + enterprise in one config |
| Confidence-driven (Beta distribution) | Evidence-weighted, not just time |
| Production-ready (pip install) | vs paper prototypes |

### Recommended Implementation Priority

1. **Bucket Bridge Reasoning** — AMF 的 detect_and_archive_contradictions 需要增加"受影响领域"推理
2. **Bitemporal Fields** — 给 MemoryNode 加 `valid_at` 和 `invalid_at`（与 `created`/`modified` 不同）
3. **Stale-Successor Links** — 归档时记录 `superseded_by: node_id`
4. **2-Pass Query Verification** — 检索后验证前提是否来自 stale 记忆
