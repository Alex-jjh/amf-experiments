"""Build READING_LIST.md from readinglist_manifest.json + the original 8-paper manifest.
Each entry gets a 'what to extract' question keyed by arxiv id.
Run: agent-memory-fabric/.venv/bin/python build_readinglist_md.py
"""
import json, os

D = "papers-2026-06"
rl = json.load(open(f"{D}/readinglist_manifest.json"))
orig = json.load(open(f"{D}/manifest.json"))
for r in orig:  # the original 8 have no tier; tag them
    r["tier"] = r.get("tier", 4)
    r.setdefault("label", "")

# arxiv_id -> the single question to answer while reading
ASK = {
    # Tier 1
    "2505.00675": "Du's axes = representations × 6 operations. Which AMF cells does it NOT have? (transparency layer? prospective/normative/metamemory tiers? recoverable states?) This is your #1 cite-and-distinguish.",
    "2512.13564": "The community flagship (HF#1). Its forms×functions×dynamics lens — does 'functions' subsume your content tiers? Where's its ceiling vs your cross-product + transparency axis?",
    "2504.15965": "Huawei's 'three dimensions × eight quadrants' = the closest thing to a cross-product matrix (but only 8 cells). Exactly how do its 3 dims differ from your 8×4? This is the paper that most resembles your structure — pin the delta precisely.",
    "2604.08224": "Its parametric-vs-externalized split IS your T5a/T5b, framed first; 'harness' rhymes with your 4 layers. Concede priority on what, keep what?",
    # Tier 2 — confirm the P2 moat
    "2507.03724": "MemOS = your closest P2 prior art. Read the MemLifecycle FSM section. States? Recovery (Time Machine)? Transition triggers — is contradiction EVER a first-class predicate, or only merge? Confirm with your own eyes before writing P2's novelty claim.",
    "2505.22101": "MemOS v1 — same as above, the earlier framing. Cross-check the state names & transition predicates against v2.",
    "2605.06527": "STALE/CUP-Mem — your own cited inspiration (bucket-bridge cascade). Does it have RECOVERABLE states + TIME-decay, or is it contradiction/evidence-only? This is the line you must not overstep when claiming P2 novelty.",
    "2501.13956": "Zep/Graphiti — bitemporal valid_at/invalid_at. Confirm: no discrete states, no recovery, no time-decay (GitHub #1300). Adopt their 4-timestamp edge schema; cite as bitemporal prior art.",
    "2506.06326": "MemoryOS — heat formula + LFU eviction + STM/MTM/LTM tiers. A decay system without contradiction or recovery; useful as a 'time-only' baseline for the SIR ablation.",
    # Tier 2b — P3 prior art
    "2508.19828": "Memory-R1 — RL-trained ADD/UPDATE/DELETE/NOOP over an EXTERNAL store. The action space your P3 must extend with lifecycle-state transitions + abstain. Cite as the trained-write-policy baseline.",
    "2510.24020": "FiSCoRe — trains calibrated abstention into weights (= your T7 head). Read for: how they reward calibration. Your delta = staleness-CONDITIONED abstention tied to the state machine.",
    "2509.25911": "Mem-α — RL-trained memory CONSTRUCTION policy (core/episodic/semantic), external store, 30k→400k generalization. Trained-write prior art; external store = your distinction.",
    "2601.01885": "AgeMem — unified LTM/STM ops as RL-trained tool actions; closest to 'lifecycle management' but no formal states/recovery. Pin the gap.",
    "2601.05171": "Inside Out / MemListener — distills ADD/UPDATE/DELETE into a small model over a PersonaTree. Trained structured-edit emission; cite-and-distinguish on recoverable states.",
    "2508.06433": "Memp — externalized↔internalized PROCEDURAL memory split + distillation. Concede T5a/T5b priority here; your delta is lifecycle, not procedural.",
    # Tier 3 — surveys / benchmarks / context
    "2512.23343": "AI-Meets-Brain — cognitive-neuroscience-grounded unifying survey + a scope dimension. Concede: cognitive grounding & Global/Project/Session scope are NOT your novelty.",
    "2602.05665": "Graph-based Agent Memory taxonomy — 4-stage Extraction/Storage/Retrieval/Evolution pipeline. Scope your KG/bitemporal claims against it.",
    "2601.09113": "AI Hippocampus (TMLR) — implicit/explicit/agentic paradigms, peer-reviewed brain-grounded. Raises the bar: cognitive grounding is table stakes now.",
    "2602.19320": "Anatomy of Agentic Memory — empirical metric-VALIDITY & system-cost critique. Frame SIR/STA/AP/MCT as the constructive answer to their critique; use their comparison table to place AMF.",
    "2603.07670": "Du (temporal-scope/substrate/control-policy) — write-manage-read loop = 3 of your 4 layers; has a §6.8 'where memory types matter' cross-cut. The closest conceptual move to your matrix without drawing the grid.",
    "2602.06052": "Huang — substrate/cognition/subject taxonomy. Another competing axis set; note overlaps.",
    "2603.11768": "Governing Evolving Memory / SSGM — 'gated write transition' overlaps your Write layer; evolution+safety axes overlap Transparency. SSGM is a gate, not a 4-state recoverable FSM.",
    "2309.02427": "CoALA — the canonical cognitive-architecture-for-agents paper (working/episodic/semantic/procedural). The lineage your tiers descend from; cite as the origin, concede the 4 standard tiers.",
    "2507.07957": "MIRIX — 6 memory types (core/episodic/semantic/procedural/resource/knowledge-vault). A system, not a survey; shows the 'more tiers' move is already out there.",
    "2602.22769": "AMA-Bench — YOUR PRIMARY AGENT-TASK ARENA. SimpleMem 18% < RAG 42% < causality-graph 57%; memory design is the bottleneck. Read the task design + metrics; this is where you prove 'structure pays off'.",
    "2510.27246": "BEAM — long-context memory benchmark incl. a Contradiction Resolution dimension (closest partial overlap with SIR). Candidate eval set for the ablation.",
    "2503.23514": "LIFESTATE-Bench — narrative character state tracking. Weak STA analog; note it measures narrative state, not memory-FSM correctness.",
    "2410.10813": "LongMemEval — the established 5-dimension benchmark incl. Knowledge Updates (weak SIR analog). Know it as the standard you're NOT competing on for recall.",
    "2504.14225": "PersonaMem — evolving-preference tracking (accuracy, not intrusion rate). Context for T8 normative / preference memory eval.",
    "2601.07978": "Wolff & Bennati — Cost per Successful Query (CpSQ), per-query not per-transition. Closest cost metric to your MCT; cite as the cost-metric prior art.",
    "2605.23986": "MemForest — hierarchical efficient memory + aggregate token/throughput metrics. Cost-engineering context.",
    # Batch 3 (2026-06-07): ICML-vol2 + direct-link classics
    "2603.03296": "PlugMem (ICML'26) — task-agnostic PLUGIN memory: compresses raw trajectories into a facts+skills memory graph WITHOUT touching the agent. The 'don't modify the agent' stance; compare to AMF as a standalone fabric.",
    "2606.06036": "MRAgent (ICML'26) 'Memory is Reconstructed, Not Retrieved' — associative GRAPH memory, retrieval RE-built during reasoning as evidence changes (not static retrieve-then-reason). Challenges AMF's proactive-gateway framing.",
    "2602.01869": "ProcMEM / Skill-Pro (ICML'26, retitled) — distills episodic traces into executable Skills, verified via Non-Parametric PPO + PPO gate; 816-token footprint. Closest procedural-memory prior art to your T5.",
    "2502.12110": "A-Mem — Zettelkasten agentic memory (LLM-driven note linking + evolution). Organization, not lifecycle; complementary to AMF. Repo already cloned; read for the evolution trigger.",
    "2504.19413": "Mem0 — the production-memory paper. ADD/UPDATE/DELETE/NOOP write path + LoCoMo numbers you must NOT compete on. The canonical flat extracted-fact baseline.",
    "2310.08560": "MemGPT — OS-metaphor origin (virtual context, paging core/archival memory). Foundational; the tiered-memory lineage your Storage layer descends from.",
    "2305.10250": "MemoryBank — early long-term memory w/ Ebbinghaus-curve forgetting. One of the FIRST decay mechanisms; cite as decay prior art (predates CortexGraph).",
    "2308.08239": "MemoChat — tuning LLMs to use 'memos' for long-range consistency. Early trained-memory-use work; context for P3 lineage.",
    "2410.14052": "MemTree — dynamic hierarchical TREE memory (isolated convos -> schemas). Structured-memory alternative; relevant to T4 organization + TencentDB layering comparison.",
    "2605.20833": "MemGym (ICML'26) — unifying long-horizon memory ENV across dialogue/deep-research/coding/computer-use. A SECOND agent-task arena alongside AMA-Bench; read both before fixing your eval.",
}

TIER_TITLES = {
    1: "Tier 1 — MUST READ (the crowded-taxonomy lane; the backbone of P1's related work). Read each asking: *what are its axes, and which AMF cells are empty in it?*",
    2: "Tier 2 — SHOULD READ (confirm your moat with your own eyes — P2 state machine & P3 trained-memory prior art). Don't write a novelty claim on second-hand summaries.",
    3: "Tier 3 — SKIM / KNOW IT EXISTS (other surveys, benchmarks, cost context). Read abstract + the one relevant section.",
    4: "Already digested (the original 8-paper batch — see LANDSCAPE §3).",
}

by_tier = {1: [], 2: [], 3: [], 4: []}
for r in rl:
    by_tier[r["tier"]].append(r)
for r in orig:
    by_tier[4].append(r)
for t in by_tier:
    by_tier[t].sort(key=lambda x: x["arxiv_id"])

L = []
L.append("# AMF Reading List — Prioritized (2026-06-06)\n")
L.append("*All PDFs are in `papers-2026-06/`. Metadata: `readinglist_manifest.json` (Tiers 1–3) + `manifest.json` (the original 8). "
         "Every arxiv ID below was validated against the live arxiv API — all resolved, none hallucinated. "
         "Notably **PMD (Salesforce) is absent** — it has no arxiv paper, confirming the earlier 'unverified' flag.*\n")
L.append("**How to use this:** read Tier 1 closely (they decide P1's framing), spot-check Tier 2 (they decide whether your P2/P3 novelty claims are safe), skim Tier 3. "
         "For each paper the **→ extract** line is the *one question* to answer while reading — jot the answer and it becomes a cite-and-distinguish sentence.\n")
L.append("Reconciled positioning that this list supports: see `AMF_POSITION_RECONCILED_2026-06.md`.\n")
L.append("**Updated 2026-06-07** with ICML-2026 vol.2 + classics (PlugMem, MRAgent, ProcMEM/Skill-Pro, A-Mem, Mem0, MemGPT, MemoryBank, MemoChat, MemTree, MemGym). "
         "Three ICML-2026 accepts (MemDecoder, Textual SGD/TSGD, MemIncept) are **not yet on arXiv** — tracked in `papers-2026-06/WATCHLIST_no_arxiv.md` with poster links + abstracts.\n")

total_new = len(by_tier[1]) + len(by_tier[2]) + len(by_tier[3])
L.append(f"**{total_new} new PDFs downloaded** ({len(by_tier[1])} Tier-1, {len(by_tier[2])} Tier-2, {len(by_tier[3])} Tier-3) + {len(by_tier[4])} already-digested.\n")
L.append("---\n")

for t in (1, 2, 3):
    L.append(f"## {TIER_TITLES[t]}\n")
    for i, r in enumerate(by_tier[t], 1):
        ask = ASK.get(r["arxiv_id"], "")
        auth = ", ".join(r["authors"][:3]) + (" et al." if len(r["authors"]) > 3 else "")
        L.append(f"### {t}.{i} {r['title']}")
        L.append(f"- `{r['version']}` · {auth} · {r['published'][:7]} · [{r['arxiv_id']}]({r['abs_url']})")
        L.append(f"- 📄 `{r['pdf_file']}`")
        if ask:
            L.append(f"- **→ extract:** {ask}")
        L.append("")
    L.append("")

L.append(f"## {TIER_TITLES[4]}\n")
L.append("Already read & cross-cut in the landscape (MemoryArena, Darwinian Memory, MemOCR, JitRL, GRU-Mem, MemEvolve, SimpleMem, Omni-SimpleMem). PDFs in the same dir.\n")

L.append("---\n")
L.append("## Suggested order (if you only have a few evenings)\n")
L.append("1. **Du 2505.00675** + **Huawei 2504.15965** — the two closest structural competitors to your 8×4. Settle the P1 framing first.\n"
         "2. **MemOS 2507.03724** + **STALE/CUP-Mem 2605.06527** + **Zep 2501.13956** — the three that bound your P2 novelty. Confirm the 'nobody combines recoverable + time + contradiction' claim yourself.\n"
         "3. **AMA-Bench 2602.22769** — your evaluation arena; read the task & metric design before designing the SIR ablation.\n"
         "4. **Hu 2512.13564** + **Anatomy 2602.19320** — the flagship survey + the metric-validity critique your SIR/STA/AP/MCT must answer.\n"
         "5. Everything else as needed.\n")

out = "\n".join(L)
open(f"{D}/../READING_LIST.md", "w").write(out)
print(f"Wrote deep-research/READING_LIST.md — {len(out):,} chars")
print(f"Tier counts: T1={len(by_tier[1])} T2={len(by_tier[2])} T3={len(by_tier[3])} already={len(by_tier[4])}")
# sanity: any candidate missing an ASK entry?
missing = [r["arxiv_id"] for t in (1,2,3) for r in by_tier[t] if r["arxiv_id"] not in ASK]
print("missing ASK:", missing or "none")
