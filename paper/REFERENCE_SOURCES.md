# Reference Sources — All Intellectual Origins for AMF Papers

This document consolidates ALL sources of ideas, theories, and systems that inform AMF.
Alex will manually curate into proper BibTeX citations.

---

## Cognitive Science & Neuroscience

### Memory Taxonomy
- Tulving (1972) "Episodic and semantic memory" — the foundational distinction
- Squire (1992) "Memory and the hippocampus" — explicit/implicit taxonomy
- Baddeley & Hitch (1974) "Working memory" — capacity-limited active processing
- Miller (1956) "The magical number seven" — capacity limits
- Collins & Quillian (1969) "Retrieval time from semantic memory" — semantic networks

### Decay & Forgetting
- Ebbinghaus (1885) forgetting curve — exponential decay
- Anderson & Schooler (1991) "Reflections of the environment in memory" — power-law access patterns
- Loftus (1975) "Leading questions and the eyewitness report" — memory interference/override

### Specialized Memory Types
- McDaniel & Einstein (2007) — Prospective memory (future intentions)
- Nelson & Narens (1990) — Metamemory (monitoring-control framework, JOL, FOK)
- Brown & Kulik (1977) — Flashbulb memory (high-consequence single-shot)
- Johnson (1993) — Source Monitoring Framework (provenance)
- McGaugh — Amygdala modulation hypothesis (emotional/affective memory)
- Wegner (1985) — Transactive memory (group knowledge distribution)
- Halbwachs — Collective memory
- O'Keefe & Nadel (1978) — Spatial memory / cognitive maps
- Fitts & Posner — Skill acquisition stages (cognitive → associative → autonomous)

### Consolidation & Sleep
- Wilson & McNaughton (1994) — Hippocampal replay during sleep
- Complementary Learning Systems (CLS) — Kumaran, Hassabis, McClelland (2016 update)
- Nader, Schafe & LeDoux (2000) — Reconsolidation (reactivated memories become labile)
- Multiple Trace Theory (Nadel & Moscovitch, 1997)

### Unified Theories
- Newell (1990) "Unified Theories of Cognition"
- Tulving (2002) — Chronesthesia (mental time travel)
- Clark & Chalmers (1998) — Extended Mind Thesis

---

## Computational Neuroscience & Mathematics

### Free Energy Principle
- Friston (2006+) — Free Energy Principle, Active Inference
- "All living systems minimize variational free energy (prediction error)"
- Memory = parameterization of the agent's generative model
- Forgetting = removing parameters that increase prediction error

### Category Theory
- Ehresmann & Vanbremeersch — Memory Evolutive Systems (MES)
  - Dynamic categories that evolve through complexification (colimit)
- Spivak — Categorical Databases (CQL)
  - Schema evolution via Kan extensions (zero data loss migration)
- Connects to: consolidation = colimit, schema change = Kan extension

### Cognitive Architectures
- ACT-R (Anderson, 2004) — Activation-based retrieval, power-law decay, retrieval threshold
- SOAR (Laird, Newell, Rosenbloom) — 3 LTM systems + working memory + chunking
- Common Model of Cognition

---

## Computer Science Paradigms

### OS & Systems
- Page replacement (Clock/LRU) — referenced → unreferenced → evicted
- Generational GC (Ungar, 1984) — infant mortality, promotion to old gen
- MemGPT/Letta (Packer et al., 2023) — virtual memory for LLM context
- Caching hierarchies (L1/L2/L3/RAM/SSD) — latency-capacity tradeoff

### Data Structures & Databases
- Write-Ahead Logs (WAL) — durability through pre-logging
- Event Sourcing / CQRS — immutable event stream + derived views
- Content-Addressable Memory (CAM) — retrieval by content not address
- Persistent/Immutable data structures — versioning without overwrite
- Bloom filters — probabilistic membership testing, dedup
- Memoization — caching computation results
- Bitemporal databases (Snodgrass, 1999) — valid_time + transaction_time

### Knowledge Representation
- Truth Maintenance Systems (de Kleer, 1986) — IN/OUT/UNKNOWN with dependency propagation
- Knowledge graphs — entity-relation topology
- Ontologies — formal concept hierarchies

---

## Agent Memory Systems (Competitors & References)

### No Lifecycle Management
- **Mem0** (2024): Passive extraction + hash dedup + hybrid retrieval
  - GitHub: https://github.com/mem0ai/mem0
  - Claims 92.5% LoCoMo; independent eval shows 49% LongMemEval
- **Letta/MemGPT** (2023): OS-inspired paging (core/recall/archival)
  - Paper: arXiv:2310.08560
  - 14pp degradation over 72-hour windows
- **A-Mem** (NeurIPS 2025): Zettelkasten self-organizing memory
  - Paper: arXiv:2502.12110
  - GitHub: https://github.com/agentica-project/agentic-memory

### Continuous Decay
- **CortexGraph**: Ebbinghaus power-law, promote/forget thresholds
  - GitHub: https://github.com/prefrontal-systems/cortexgraph
  - AGPL-3.0 (algorithms only, no code copy)

### Stage/Lifecycle Systems
- **StageMem** (Han, Apr 2026): 3-stage, confidence×strength, overflow-triggered
  - Paper: arXiv:2604.16774
  - Author: Jiarui Han (j22han@uwaterloo.ca, Waterloo undergrad)
- **AMV-L** (Georgia Tech, Feb 2026): Value-driven promotion/demotion/eviction
  - Focus: tail-latency control (3.1x throughput, 4.2x latency reduction)

### Temporal Invalidation
- **Zep/Graphiti**: Temporal KG with valid_at/invalid_at on edges
  - GitHub: https://github.com/getzep/graphiti
  - Reports 94.8% DMR, 18.5% improvement on LongMemEval
- **VersionRAG** (2025): Version-aware RAG for evolving documents
  - Paper: arXiv:2510.08109
  - VersionQA benchmark: naive RAG 58%, VersionRAG 90%

### Contradiction Detection
- **CUP-Mem** (STALE SOTA, 68%): 5-step pipeline with bucket bridge
  - Part of STALE repo: https://github.com/icedreamc/STALE
  - Key innovation: affected domain cascade reasoning

### Production Systems (Proprietary, studied from source)
- **Claude Code**: 4-type memory + Sonnet ranker + forked extraction + manifest
- **Quick Desktop (Amazon Q)**: Bayesian confidence + multi-pipeline + trim scoring
- **AgentCore (Bedrock)**: Policy-based composition + retrieve-then-consolidate

### Other Referenced Systems
- **Hindsight**: RRF + multiplicative boosts + cross-encoder reranking (MIT)
- **GAAMA**: PPR + entity extraction + Graph Edit Learning (MIT)
- **GraphRAG**: Entity extraction with gleaning + community detection (MIT)
- **LightRAG**: Pluggable storage backends + concurrent locks (MIT)
- **MemoryOS**: Heat-based scoring + LFU eviction (Apache 2.0)
- **Cognee**: Feedback-weighted retrieval + session cache (Apache 2.0)
- **OpenClaw**: 6-signal scorer + dreaming phases
- **Hermes**: Session-frozen memory with provider plugins

---

## Benchmarks

### Staleness & Contradiction
- **STALE** (May 2026): 400 scenarios, 3 probing dimensions (SR/PR/IPA)
  - Paper: arXiv:2605.06527
  - Dataset: https://huggingface.co/datasets/STALEproj/STALE
  - Best: CUP-Mem 68%, Gemini-3.1-pro 55.2%, most systems < 20%
- **PersistBench** (Feb 2026): When to forget. 53% median failure rate.
  - Paper: arXiv:2602.01146
- **ConflictBank** (NeurIPS 2024): 7.45M claim-evidence pairs
  - Paper: NeurIPS 2024 poster

### Temporal & Version
- **VersionQA** (2025): 100 versioned queries, naive RAG 58%
  - Paper: arXiv:2510.08109
- **BeliefShift** (Mar 2026): 2400 multi-session trajectories, 4 metrics (BRA/DCS/CRR/ESI)
  - Paper: arXiv:2603.23848

### Scale & Comprehensiveness
- **BEAM** (ICLR 2026): 2000 questions, 100K-10M tokens, 10 categories
  - Paper: arXiv:2510.27246
  - Key finding: Mem0 drops 91.6→48.6 at 10M
- **LongMemEval** (ICLR 2025): 5 core abilities, 500 questions
  - Paper: arXiv:2410.10813
- **LoCoMo** (SNAP): 10 sessions, 1540 questions, 5 categories
  - GitHub: https://github.com/snap-research/locomo

### Enterprise & Task Completion
- **STATE-Bench** (Microsoft, May 2026): 450 tasks, 3 domains
  - GitHub: https://github.com/microsoft/STATE-Bench
  - Requires GPT-5.1 for locked evaluation

### Other
- **EverMemBench** (2026): Multi-party, 1M+ tokens, temporal evolution
- **MemoryAgentBench** (ICLR 2026): Incremental multi-turn evaluation
- **PersonaMem-v2** (2025): 1000 interactions, 20K+ preferences, 128K tokens
- **AGM-Bench** (ICLR 2026 Workshop): 2400 AGM belief revision scenarios

---

## Emerging Paradigms

- **MCP (Model Context Protocol)**: Tools as externalized procedural memory
- **Karpathy's LLM Wiki pattern** (2026): Agent maintains evolving markdown knowledge base.
  - Gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
  - Three layers: raw sources (immutable) / wiki (LLM-owned) / schema (CLAUDE.md/AGENTS.md)
  - Operations: ingest, query, **lint** (orphan/contradiction/stale-claim sweep)
  - Index-based navigation (`index.md`) over embedding RAG at moderate scale
  - "Good answers can be filed back into the wiki as new pages" — query→wiki promotion
- **Agent-Computer Interfaces (ACI)**: Screen/file state as extended working memory
- **Extended Mind Thesis** (Clark & Chalmers, 1998): External tools as cognitive elements
- **Multi-agent memory sharing**: Consensus vs private memory
- **Self-evolving agents**: Memory that changes the agent's own behavior

---

## Historical Vision

- **Vannevar Bush** (1945) "As We May Think", *Atlantic Monthly* — the **Memex**:
  personal curated knowledge store with associative trails between documents.
  The unsolved piece in 1945 was *who maintains the connections*; LLMs now handle
  bookkeeping at zero marginal cost. Direct ancestor of modern hypertext, wikis,
  and the LLM Wiki pattern.

---

## Surveys & Taxonomies (2024-2026)

- Hu et al. (Dec 2025) "Memory in the Age of AI Agents"
- Yang et al. (Feb 2026) "Graph-based Agent Memory: Taxonomy, Techniques, and Applications"
- Du (Mar 2026) "Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers" (UT Dallas)
- Awesome Memory for Agents (清华): https://github.com/TsinghuaC3I/Awesome-Memory-for-Agents
- Agent Memory Paper List: https://github.com/Shichun-Liu/Agent-Memory-Paper-List
