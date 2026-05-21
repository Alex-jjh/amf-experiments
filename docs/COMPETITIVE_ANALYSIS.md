# AMF Competitive Analysis & Benchmark Strategy

*Updated: 2026-05-21 | Based on Deep Research + Web Survey*

---

## 1. Direct Competitors (Lifecycle-Managed Memory)

### StageMem (arXiv:2604.16774, April 2026)

**What it is:** Three-stage lifecycle memory: Transient → Working → Durable

**Architecture:**
- Each memory item has: `confidence` (semantic gate) and `strength` (retention depth)
- Promotion rule: `promote(i) = I[c_i >= τ_c] · I[m_i >= τ_m]` (confidence-gated strength)
- Overflow-triggered transitions (not time-based like AMF)
- Eviction thresholds become stricter in deeper layers

**How AMF differs:**
- AMF: 4 states (Active/Decided/Archived/Expired) vs StageMem: 3 stages
- AMF: time-based + contradiction-based transitions vs StageMem: capacity-overflow triggers only
- AMF: explicit contradiction detection (LLM) vs StageMem: no semantic validation
- AMF: user-visible states (Obsidian transparency) vs StageMem: hidden internal stages
- **AMF's edge:** Contradiction-driven archival (semantic staleness) + discrete recoverable states

**Weaknesses (from their paper):**
> "External adaptation does not preserve equal diagnostic strength across datasets, so the paper's main claims rely primarily on controlled pressure regimes and mechanism ablations, with external results serving mainly as compatibility and boundary evidence."

---

### AMV-L (Georgia Tech, February 2026)

**What it is:** Value-driven promotion/demotion/eviction across lifecycle tiers

**Architecture:**
- Each memory has a "continuously updated utility score"
- Value-driven promotion, demotion, eviction (like OS virtual memory)
- Focus: tail-latency control (performance engineering, not semantic quality)
- Results: 3.1x throughput, 4.2x latency reduction vs TTL baselines

**How AMF differs:**
- AMV-L focuses on **performance** (latency, throughput)
- AMF focuses on **semantic correctness** (staleness, contradictions, precision)
- AMV-L: utility-score-driven (continuous) vs AMF: rule+LLM-driven (discrete + semantic)
- **AMF's edge:** Quality-focused (SIR, contradiction detection) vs AMV-L's perf-focused (latency)

---

### Zep/Graphiti (Production system)

**What it is:** Temporally-aware knowledge graph with date-range validity periods

**Architecture:**
- Graph G = (N, E, φ) where φ captures temporal metadata
- When facts change, old ones get explicit invalidation (not deletion)
- Preserves historical context with date-range validity
- Reports: 94.8% on DMR, up to 18.5% improvement on LongMemEval

**How AMF differs:**
- Zep: graph-based temporal invalidation vs AMF: state machine + confidence tracking
- Zep: requires Neo4j infrastructure vs AMF: file-based (Markdown + SQLite)
- Zep: no "Decided" or "Expired" states vs AMF: full 4-state lifecycle
- **AMF's edge:** Simpler infrastructure + parameter-driven universality (personal + enterprise)

---

## 2. AMF's Unique Contribution Points

| Dimension | AMF | StageMem | AMV-L | Zep | Mem0 | CortexGraph |
|-----------|-----|----------|-------|-----|------|-------------|
| Discrete states | 4 (A/D/Ar/E) | 3 (T/W/D) | Tiers (no names) | None | None | None |
| Contradiction detection | LLM-driven | None | None | Date-range | LLM resolver | None |
| Recoverable archive | ✅ | ✅ | ✅ | ✅ (historical) | ❌ (UPDATE/DELETE) | ❌ (decay to 0) |
| User transparency | Obsidian files | Hidden | Hidden | Dashboard | Hidden | Hidden |
| Time + Semantic transitions | Both | Overflow only | Utility only | Time only | None | Time only |
| Parameter universality | ✅ (personal + enterprise) | ❌ (capacity-only) | ❌ (perf-only) | ❌ (graph-only) | ❌ | ❌ |

**AMF's genuinely novel contributions:**
1. **States encode intent** — "deliberately archived" vs "naturally forgotten" (vs CortexGraph where decay=0 is ambiguous)
2. **Contradiction-driven transitions** — Semantic (not just temporal) staleness detection
3. **Parameter-driven universality** — Same architecture handles personal facts (volatile) + enterprise rules (permanent)
4. **File-based transparency** — User can browse, edit, pin memories in Obsidian

---

## 3. Benchmark Strategy

### Priority Ranking

| # | Benchmark | Tests | AMF Advantage | Effort | Availability |
|---|-----------|-------|---------------|--------|-------------|
| 1 | **STALE** | Implicit conflict detection | Core strength (contradiction detection) | Low | ✅ HuggingFace |
| 2 | **PersistBench** | When to forget | Tests archival precision | Low | ✅ arxiv |
| 3 | **BeliefShift** | Temporal belief dynamics | Tests state transitions over time | Medium | ✅ arxiv |
| 4 | **VersionQA** | Temporal version queries | Tests "what's true NOW" | Low | ✅ 100 questions |
| 5 | **BEAM** | Scale degradation (10M tokens) | Proves archival prevents degradation | High | ✅ ICLR 2026 |
| 6 | **LongMemEval** | 5-dimension comprehensive | Established baseline comparison | Medium | ✅ ICLR 2025 |
| 7 | **STATE-Bench** | Enterprise task improvement | End-to-end value proof | High | ✅ GitHub |

### Recommended Composite Suite

**Phase 1 (Core Lifecycle — proves the state machine works):**
- STALE: AMF's `detect_and_archive_contradictions` → SIR = 0
- PersistBench: AMF's discrete ARCHIVED state → knows when to forget
- VersionQA: AMF's temporal transitions → retrieves current version

**Phase 2 (Multi-dimensional — proves it's competitive overall):**
- BEAM at scale: AMF's archival prevents Mem0-style degradation (91.6→48.6%)
- BeliefShift: AMF's state transitions track belief evolution
- LongMemEval: Head-to-head with Mem0, Zep baselines

**Phase 3 (Universality — proves parameter-driven adaptation):**
- STATE-Bench: Enterprise procedural knowledge (no-decay config)
- LoCoMo: Personal conversation facts (active-decay config)
- Show SAME architecture, different params, competitive on both

---

## 4. Novel Metrics to Propose (Paper Contribution)

| Metric | What it measures | Why novel |
|--------|-----------------|-----------|
| **State Transition Accuracy** | % of transitions that are correct (should archive → did archive) | No benchmark currently measures this |
| **Archival Precision** | % of archived memories that SHOULD have been archived | Prevents measuring "aggressive = good" |
| **Maintenance Cost per Transition** | LLM calls + latency per state change | UT Dallas survey calls this "frequently overlooked" |
| **Staleness Intrusion Rate (SIR)** | % of stale memories in retrieval results | AMF's signature metric |

---

## 5. Publication Strategy

| Venue | Deadline | Framing | What to show |
|-------|----------|---------|-------------|
| **ICLR 2026 MemAgents Workshop** | ? | Architecture + STALE results | "Lifecycle as principled memory management" |
| **CHI 2027 LBW** | ~Sep 2026 | User transparency | "Discrete states enable user understanding of memory lifecycle" |
| **EMNLP 2026** | Aug 2, 2026 | Empirical evaluation | Multi-benchmark (STALE + BEAM + LongMemEval) ablation |
| **NeurIPS 2026** | May 2026 (passed) | Full architecture paper | Wait for 2027 |

---

## 6. Key Positioning Statement

> AMF introduces **discrete lifecycle states** as a principled alternative to continuous decay for agent memory management. Unlike systems that either never forget (Mem0, Letta), fade continuously without semantic awareness (CortexGraph), or trigger only on capacity overflow (StageMem, AMV-L), AMF transitions memories between states based on **both temporal signals and semantic contradiction detection**. This enables a single architecture to handle volatile personal facts (aggressive archival) and permanent procedural knowledge (no archival) through parameter adjustment alone — a property we term **parameter-driven universality**.
