# AMF Reading List — Prioritized (2026-06-06)

*All PDFs are in `papers-2026-06/`. Metadata: `readinglist_manifest.json` (Tiers 1–3) + `manifest.json` (the original 8). Every arxiv ID below was validated against the live arxiv API — all resolved, none hallucinated. Notably **PMD (Salesforce) is absent** — it has no arxiv paper, confirming the earlier 'unverified' flag.*

**How to use this:** read Tier 1 closely (they decide P1's framing), spot-check Tier 2 (they decide whether your P2/P3 novelty claims are safe), skim Tier 3. For each paper the **→ extract** line is the *one question* to answer while reading — jot the answer and it becomes a cite-and-distinguish sentence.

Reconciled positioning that this list supports: see `AMF_POSITION_RECONCILED_2026-06.md`.

**Updated 2026-06-07** with ICML-2026 vol.2 + classics (PlugMem, MRAgent, ProcMEM/Skill-Pro, A-Mem, Mem0, MemGPT, MemoryBank, MemoChat, MemTree, MemGym). Three ICML-2026 accepts (MemDecoder, Textual SGD/TSGD, MemIncept) are **not yet on arXiv** — tracked in `papers-2026-06/WATCHLIST_no_arxiv.md` with poster links + abstracts.

**41 new PDFs downloaded** (7 Tier-1, 14 Tier-2, 20 Tier-3) + 8 already-digested.

---

## Tier 1 — MUST READ (the crowded-taxonomy lane; the backbone of P1's related work). Read each asking: *what are its axes, and which AMF cells are empty in it?*

### 1.1 From Human Memory to AI Memory: A Survey on Memory Mechanisms in the Era of LLMs
- `2504.15965v2` · Yaxiong Wu, Sheng Liang, Chen Zhang et al. · 2025-04 · [2504.15965](http://arxiv.org/abs/2504.15965v2)
- 📄 `2504.15965_Huawei_3dim8quadrant.pdf`
- **→ extract:** Huawei's 'three dimensions × eight quadrants' = the closest thing to a cross-product matrix (but only 8 cells). Exactly how do its 3 dims differ from your 8×4? This is the paper that most resembles your structure — pin the delta precisely.

### 1.2 Rethinking Memory in LLM based Agents: Representations, Operations, and Emerging Topics
- `2505.00675v3` · Yiming Du, Wenyu Huang, Danna Zheng et al. · 2025-05 · [2505.00675](http://arxiv.org/abs/2505.00675v3)
- 📄 `2505.00675_Du_RethinkingMemory.pdf`
- **→ extract:** Du's axes = representations × 6 operations. Which AMF cells does it NOT have? (transparency layer? prospective/normative/metamemory tiers? recoverable states?) This is your #1 cite-and-distinguish.

### 1.3 Memory in the Age of AI Agents
- `2512.13564v2` · Yuyang Hu, Shichun Liu, Yanwei Yue et al. · 2025-12 · [2512.13564](http://arxiv.org/abs/2512.13564v2)
- 📄 `2512.13564_Hu_MemoryAgeOfAgents.pdf`
- **→ extract:** The community flagship (HF#1). Its forms×functions×dynamics lens — does 'functions' subsume your content tiers? Where's its ceiling vs your cross-product + transparency axis?

### 1.4 PlugMem: A Task-Agnostic Plugin Memory Module for LLM Agents
- `2603.03296v1` · Ke Yang, Zixi Chen, Xuan He et al. · 2026-02 · [2603.03296](http://arxiv.org/abs/2603.03296v1)
- 📄 `2603.03296_PlugMem.pdf`
- **→ extract:** PlugMem (ICML'26) — task-agnostic PLUGIN memory: compresses raw trajectories into a facts+skills memory graph WITHOUT touching the agent. The 'don't modify the agent' stance; compare to AMF as a standalone fabric.

### 1.5 Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering
- `2604.08224v1` · Chenyu Zhou, Huacan Chai, Wenteng Chen et al. · 2026-04 · [2604.08224](http://arxiv.org/abs/2604.08224v1)
- 📄 `2604.08224_Externalization_review.pdf`
- **→ extract:** Its parametric-vs-externalized split IS your T5a/T5b, framed first; 'harness' rhymes with your 4 layers. Concede priority on what, keep what?

### 1.6 MemGym: a Long-Horizon Memory Environment for LLM Agents
- `2605.20833v1` · Wujiang Xu, Yu Wang, Kai Mei et al. · 2026-05 · [2605.20833](http://arxiv.org/abs/2605.20833v1)
- 📄 `2605.20833_MemGym.pdf`
- **→ extract:** MemGym (ICML'26) — unifying long-horizon memory ENV across dialogue/deep-research/coding/computer-use. A SECOND agent-task arena alongside AMA-Bench; read both before fixing your eval.

### 1.7 Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents
- `2606.06036v1` · Shuo Ji, Yibo Li, Bryan Hooi · 2026-06 · [2606.06036](http://arxiv.org/abs/2606.06036v1)
- 📄 `2606.06036_MRAgent_GraphMemory.pdf`
- **→ extract:** MRAgent (ICML'26) 'Memory is Reconstructed, Not Retrieved' — associative GRAPH memory, retrieval RE-built during reasoning as evidence changes (not static retrieve-then-reason). Challenges AMF's proactive-gateway framing.


## Tier 2 — SHOULD READ (confirm your moat with your own eyes — P2 state machine & P3 trained-memory prior art). Don't write a novelty claim on second-hand summaries.

### 2.1 Zep: A Temporal Knowledge Graph Architecture for Agent Memory
- `2501.13956v1` · Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais et al. · 2025-01 · [2501.13956](http://arxiv.org/abs/2501.13956v1)
- 📄 `2501.13956_Zep_Graphiti.pdf`
- **→ extract:** Zep/Graphiti — bitemporal valid_at/invalid_at. Confirm: no discrete states, no recovery, no time-decay (GitHub #1300). Adopt their 4-timestamp edge schema; cite as bitemporal prior art.

### 2.2 A-MEM: Agentic Memory for LLM Agents
- `2502.12110v11` · Wujiang Xu, Zujie Liang, Kai Mei et al. · 2025-02 · [2502.12110](http://arxiv.org/abs/2502.12110v11)
- 📄 `2502.12110_A-Mem_paper.pdf`
- **→ extract:** A-Mem — Zettelkasten agentic memory (LLM-driven note linking + evolution). Organization, not lifecycle; complementary to AMF. Repo already cloned; read for the evolution trigger.

### 2.3 Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory
- `2504.19413v1` · Prateek Chhikara, Dev Khant, Saket Aryan et al. · 2025-04 · [2504.19413](http://arxiv.org/abs/2504.19413v1)
- 📄 `2504.19413_Mem0_paper.pdf`
- **→ extract:** Mem0 — the production-memory paper. ADD/UPDATE/DELETE/NOOP write path + LoCoMo numbers you must NOT compete on. The canonical flat extracted-fact baseline.

### 2.4 MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models
- `2505.22101v1` · Zhiyu Li, Shichao Song, Hanyu Wang et al. · 2025-05 · [2505.22101](http://arxiv.org/abs/2505.22101v1)
- 📄 `2505.22101_MemOS_v1.pdf`
- **→ extract:** MemOS v1 — same as above, the earlier framing. Cross-check the state names & transition predicates against v2.

### 2.5 Memory OS of AI Agent
- `2506.06326v1` · Jiazheng Kang, Mingming Ji, Zhe Zhao et al. · 2025-05 · [2506.06326](http://arxiv.org/abs/2506.06326v1)
- 📄 `2506.06326_MemoryOS.pdf`
- **→ extract:** MemoryOS — heat formula + LFU eviction + STM/MTM/LTM tiers. A decay system without contradiction or recovery; useful as a 'time-only' baseline for the SIR ablation.

### 2.6 MemOS: A Memory OS for AI System
- `2507.03724v4` · Zhiyu Li, Chenyang Xi, Chunyu Li et al. · 2025-07 · [2507.03724](http://arxiv.org/abs/2507.03724v4)
- 📄 `2507.03724_MemOS_v2.pdf`
- **→ extract:** MemOS = your closest P2 prior art. Read the MemLifecycle FSM section. States? Recovery (Time Machine)? Transition triggers — is contradiction EVER a first-class predicate, or only merge? Confirm with your own eyes before writing P2's novelty claim.

### 2.7 Memp: Exploring Agent Procedural Memory
- `2508.06433v4` · Runnan Fang, Yuan Liang, Xiaobin Wang et al. · 2025-08 · [2508.06433](http://arxiv.org/abs/2508.06433v4)
- 📄 `2508.06433_Memp_procedural.pdf`
- **→ extract:** Memp — externalized↔internalized PROCEDURAL memory split + distillation. Concede T5a/T5b priority here; your delta is lifecycle, not procedural.

### 2.8 Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning
- `2508.19828v5` · Sikuan Yan, Xiufeng Yang, Zuchao Huang et al. · 2025-08 · [2508.19828](http://arxiv.org/abs/2508.19828v5)
- 📄 `2508.19828_Memory-R1.pdf`
- **→ extract:** Memory-R1 — RL-trained ADD/UPDATE/DELETE/NOOP over an EXTERNAL store. The action space your P3 must extend with lifecycle-state transitions + abstain. Cite as the trained-write-policy baseline.

### 2.9 Mem-α: Learning Memory Construction via Reinforcement Learning
- `2509.25911v1` · Yu Wang, Ryuichi Takanobu, Zhiqi Liang et al. · 2025-09 · [2509.25911](http://arxiv.org/abs/2509.25911v1)
- 📄 `2509.25911_Mem-alpha.pdf`
- **→ extract:** Mem-α — RL-trained memory CONSTRUCTION policy (core/episodic/semantic), external store, 30k→400k generalization. Trained-write prior art; external store = your distinction.

### 2.10 Teaching LLMs to Abstain via Fine-Grained Semantic Confidence Reward
- `2510.24020v1` · Hao An, Yang Xu · 2025-10 · [2510.24020](http://arxiv.org/abs/2510.24020v1)
- 📄 `2510.24020_FiSCoRe_abstain.pdf`
- **→ extract:** FiSCoRe — trains calibrated abstention into weights (= your T7 head). Read for: how they reward calibration. Your delta = staleness-CONDITIONED abstention tied to the state machine.

### 2.11 Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management for Large Language Model Agents
- `2601.01885v2` · Yi Yu, Liuyi Yao, Yuexiang Xie et al. · 2026-01 · [2601.01885](http://arxiv.org/abs/2601.01885v2)
- 📄 `2601.01885_AgeMem.pdf`
- **→ extract:** AgeMem — unified LTM/STM ops as RL-trained tool actions; closest to 'lifecycle management' but no formal states/recovery. Pin the gap.

### 2.12 Inside Out: Evolving User-Centric Core Memory Trees for Long-Term Personalized Dialogue Systems
- `2601.05171v2` · Jihao Zhao, Ding Chen, Zhaoxin Fan et al. · 2026-01 · [2601.05171](http://arxiv.org/abs/2601.05171v2)
- 📄 `2601.05171_InsideOut_MemListener.pdf`
- **→ extract:** Inside Out / MemListener — distills ADD/UPDATE/DELETE into a small model over a PersonaTree. Trained structured-edit emission; cite-and-distinguish on recoverable states.

### 2.13 Skill-Pro: Learning Reusable Skills from Experience via Non-Parametric PPO for LLM Agents
- `2602.01869v3` · Qirui Mi, Zhijian Ma, Mengyue Yang et al. · 2026-02 · [2602.01869](http://arxiv.org/abs/2602.01869v3)
- 📄 `2602.01869_ProcMEM_SkillPro.pdf`
- **→ extract:** ProcMEM / Skill-Pro (ICML'26, retitled) — distills episodic traces into executable Skills, verified via Non-Parametric PPO + PPO gate; 816-token footprint. Closest procedural-memory prior art to your T5.

### 2.14 STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?
- `2605.06527v1` · Hanxiang Chao, Yihan Bai, Rui Sheng et al. · 2026-05 · [2605.06527](http://arxiv.org/abs/2605.06527v1)
- 📄 `2605.06527_STALE_CUPMem.pdf`
- **→ extract:** STALE/CUP-Mem — your own cited inspiration (bucket-bridge cascade). Does it have RECOVERABLE states + TIME-decay, or is it contradiction/evidence-only? This is the line you must not overstep when claiming P2 novelty.


## Tier 3 — SKIM / KNOW IT EXISTS (other surveys, benchmarks, cost context). Read abstract + the one relevant section.

### 3.1 MemoryBank: Enhancing Large Language Models with Long-Term Memory
- `2305.10250v3` · Wanjun Zhong, Lianghong Guo, Qiqi Gao et al. · 2023-05 · [2305.10250](http://arxiv.org/abs/2305.10250v3)
- 📄 `2305.10250_MemoryBank_Enhancing_Large_Language.pdf`
- **→ extract:** MemoryBank — early long-term memory w/ Ebbinghaus-curve forgetting. One of the FIRST decay mechanisms; cite as decay prior art (predates CortexGraph).

### 3.2 MemoChat: Tuning LLMs to Use Memos for Consistent Long-Range Open-Domain Conversation
- `2308.08239v2` · Junru Lu, Siyu An, Mingbao Lin et al. · 2023-08 · [2308.08239](http://arxiv.org/abs/2308.08239v2)
- 📄 `2308.08239_MemoChat_Tuning_LLMs_to.pdf`
- **→ extract:** MemoChat — tuning LLMs to use 'memos' for long-range consistency. Early trained-memory-use work; context for P3 lineage.

### 3.3 Cognitive Architectures for Language Agents
- `2309.02427v3` · Theodore R. Sumers, Shunyu Yao, Karthik Narasimhan et al. · 2023-09 · [2309.02427](http://arxiv.org/abs/2309.02427v3)
- 📄 `2309.02427_CoALA.pdf`
- **→ extract:** CoALA — the canonical cognitive-architecture-for-agents paper (working/episodic/semantic/procedural). The lineage your tiers descend from; cite as the origin, concede the 4 standard tiers.

### 3.4 MemGPT: Towards LLMs as Operating Systems
- `2310.08560v2` · Charles Packer, Sarah Wooders, Kevin Lin et al. · 2023-10 · [2310.08560](http://arxiv.org/abs/2310.08560v2)
- 📄 `2310.08560_MemGPT.pdf`
- **→ extract:** MemGPT — OS-metaphor origin (virtual context, paging core/archival memory). Foundational; the tiered-memory lineage your Storage layer descends from.

### 3.5 LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory
- `2410.10813v2` · Di Wu, Hongwei Wang, Wenhao Yu et al. · 2024-10 · [2410.10813](http://arxiv.org/abs/2410.10813v2)
- 📄 `2410.10813_LongMemEval.pdf`
- **→ extract:** LongMemEval — the established 5-dimension benchmark incl. Knowledge Updates (weak SIR analog). Know it as the standard you're NOT competing on for recall.

### 3.6 From Isolated Conversations to Hierarchical Schemas: Dynamic Tree Memory Representation for LLMs
- `2410.14052v3` · Alireza Rezazadeh, Zichao Li, Wei Wei et al. · 2024-10 · [2410.14052](http://arxiv.org/abs/2410.14052v3)
- 📄 `2410.14052_From_Isolated_Conversations_to.pdf`
- **→ extract:** MemTree — dynamic hierarchical TREE memory (isolated convos -> schemas). Structured-memory alternative; relevant to T4 organization + TencentDB layering comparison.

### 3.7 If an LLM Were a Character, Would It Know Its Own Story? Evaluating Lifelong Learning in LLMs
- `2503.23514v2` · Siqi Fan, Xiusheng Huang, Yiqun Yao et al. · 2025-03 · [2503.23514](http://arxiv.org/abs/2503.23514v2)
- 📄 `2503.23514_LIFESTATE-Bench.pdf`
- **→ extract:** LIFESTATE-Bench — narrative character state tracking. Weak STA analog; note it measures narrative state, not memory-FSM correctness.

### 3.8 Know Me, Respond to Me: Benchmarking LLMs for Dynamic User Profiling and Personalized Responses at Scale
- `2504.14225v2` · Bowen Jiang, Zhuoqun Hao, Young-Min Cho et al. · 2025-04 · [2504.14225](http://arxiv.org/abs/2504.14225v2)
- 📄 `2504.14225_PersonaMem.pdf`
- **→ extract:** PersonaMem — evolving-preference tracking (accuracy, not intrusion rate). Context for T8 normative / preference memory eval.

### 3.9 MIRIX: Multi-Agent Memory System for LLM-Based Agents
- `2507.07957v1` · Yu Wang, Xi Chen · 2025-07 · [2507.07957](http://arxiv.org/abs/2507.07957v1)
- 📄 `2507.07957_MIRIX.pdf`
- **→ extract:** MIRIX — 6 memory types (core/episodic/semantic/procedural/resource/knowledge-vault). A system, not a survey; shows the 'more tiers' move is already out there.

### 3.10 Beyond a Million Tokens: Benchmarking and Enhancing Long-Term Memory in LLMs
- `2510.27246v2` · Mohammad Tavakoli, Alireza Salemi, Carrie Ye et al. · 2025-10 · [2510.27246](http://arxiv.org/abs/2510.27246v2)
- 📄 `2510.27246_BEAM_benchmark.pdf`
- **→ extract:** BEAM — long-context memory benchmark incl. a Contradiction Resolution dimension (closest partial overlap with SIR). Candidate eval set for the ablation.

### 3.11 AI Meets Brain: Memory Systems from Cognitive Neuroscience to Autonomous Agents
- `2512.23343v1` · Jiafeng Liang, Hao Li, Chang Li et al. · 2025-12 · [2512.23343](http://arxiv.org/abs/2512.23343v1)
- 📄 `2512.23343_AIMeetsBrain_survey.pdf`
- **→ extract:** AI-Meets-Brain — cognitive-neuroscience-grounded unifying survey + a scope dimension. Concede: cognitive grounding & Global/Project/Session scope are NOT your novelty.

### 3.12 Cost and Accuracy of Long-Term Memory in Distributed Multi-Agent Systems Based on Large Language Models
- `2601.07978v3` · Benedict Wolff, Jacopo Bennati · 2026-01 · [2601.07978](http://arxiv.org/abs/2601.07978v3)
- 📄 `2601.07978_WolffBennati_CpSQ.pdf`
- **→ extract:** Wolff & Bennati — Cost per Successful Query (CpSQ), per-query not per-transition. Closest cost metric to your MCT; cite as the cost-metric prior art.

### 3.13 The AI Hippocampus: How Far are We From Human Memory?
- `2601.09113v1` · Zixia Jia, Jiaqi Li, Yipeng Kang et al. · 2026-01 · [2601.09113](http://arxiv.org/abs/2601.09113v1)
- 📄 `2601.09113_AIHippocampus_survey.pdf`
- **→ extract:** AI Hippocampus (TMLR) — implicit/explicit/agentic paradigms, peer-reviewed brain-grounded. Raises the bar: cognitive grounding is table stakes now.

### 3.14 Graph-based Agent Memory: Taxonomy, Techniques, and Applications
- `2602.05665v1` · Chang Yang, Chuang Zhou, Yilin Xiao et al. · 2026-02 · [2602.05665](http://arxiv.org/abs/2602.05665v1)
- 📄 `2602.05665_GraphAgentMemory_taxonomy.pdf`
- **→ extract:** Graph-based Agent Memory taxonomy — 4-stage Extraction/Storage/Retrieval/Evolution pipeline. Scope your KG/bitemporal claims against it.

### 3.15 Rethinking Memory Mechanisms of Foundation Agents in the Second Half: A Survey
- `2602.06052v3` · Wei-Chieh Huang, Weizhi Zhang, Yueqing Liang et al. · 2026-01 · [2602.06052](http://arxiv.org/abs/2602.06052v3)
- 📄 `2602.06052_Huang_substrate_survey.pdf`
- **→ extract:** Huang — substrate/cognition/subject taxonomy. Another competing axis set; note overlaps.

### 3.16 Anatomy of Agentic Memory: Taxonomy and Empirical Analysis of Evaluation and System Limitations
- `2602.19320v2` · Dongming Jiang, Yi Li, Songtao Wei et al. · 2026-02 · [2602.19320](http://arxiv.org/abs/2602.19320v2)
- 📄 `2602.19320_AnatomyAgenticMemory.pdf`
- **→ extract:** Anatomy of Agentic Memory — empirical metric-VALIDITY & system-cost critique. Frame SIR/STA/AP/MCT as the constructive answer to their critique; use their comparison table to place AMF.

### 3.17 AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications
- `2602.22769v4` · Yujie Zhao, Boqin Yuan, Junbo Huang et al. · 2026-02 · [2602.22769](http://arxiv.org/abs/2602.22769v4)
- 📄 `2602.22769_AMA-Bench.pdf`
- **→ extract:** AMA-Bench — YOUR PRIMARY AGENT-TASK ARENA. SimpleMem 18% < RAG 42% < causality-graph 57%; memory design is the bottleneck. Read the task design + metrics; this is where you prove 'structure pays off'.

### 3.18 Memory for Autonomous LLM Agents:Mechanisms, Evaluation, and Emerging Frontiers
- `2603.07670v1` · Pengfei Du · 2026-03 · [2603.07670](http://arxiv.org/abs/2603.07670v1)
- 📄 `2603.07670_Du_temporalscope_survey.pdf`
- **→ extract:** Du (temporal-scope/substrate/control-policy) — write-manage-read loop = 3 of your 4 layers; has a §6.8 'where memory types matter' cross-cut. The closest conceptual move to your matrix without drawing the grid.

### 3.19 Governing Evolving Memory in LLM Agents: Risks, Mechanisms, and the Stability and Safety Governed Memory (SSGM) Framework
- `2603.11768v2` · Chingkwun Lam, Jiaxin Li, Lingfei Zhang et al. · 2026-03 · [2603.11768](http://arxiv.org/abs/2603.11768v2)
- 📄 `2603.11768_GoverningEvolvingMemory_SSGM.pdf`
- **→ extract:** Governing Evolving Memory / SSGM — 'gated write transition' overlaps your Write layer; evolution+safety axes overlap Transparency. SSGM is a gate, not a 4-state recoverable FSM.

### 3.20 MemForest: An Efficient Agent Memory System with Hierarchical Temporal Indexing
- `2605.23986v1` · Han Chen, Zining Zhang, Wenqi Pei et al. · 2026-05 · [2605.23986](http://arxiv.org/abs/2605.23986v1)
- 📄 `2605.23986_MemForest.pdf`
- **→ extract:** MemForest — hierarchical efficient memory + aggregate token/throughput metrics. Cost-engineering context.


## Already digested (the original 8-paper batch — see LANDSCAPE §3).

Already read & cross-cut in the landscape (MemoryArena, Darwinian Memory, MemOCR, JitRL, GRU-Mem, MemEvolve, SimpleMem, Omni-SimpleMem). PDFs in the same dir.

---

## Suggested order (if you only have a few evenings)

1. **Du 2505.00675** + **Huawei 2504.15965** — the two closest structural competitors to your 8×4. Settle the P1 framing first.
2. **MemOS 2507.03724** + **STALE/CUP-Mem 2605.06527** + **Zep 2501.13956** — the three that bound your P2 novelty. Confirm the 'nobody combines recoverable + time + contradiction' claim yourself.
3. **AMA-Bench 2602.22769** — your evaluation arena; read the task & metric design before designing the SIR ablation.
4. **Hu 2512.13564** + **Anatomy 2602.19320** — the flagship survey + the metric-validity critique your SIR/STA/AP/MCT must answer.
5. Everything else as needed.
