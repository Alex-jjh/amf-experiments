export const meta = {
  name: 'amf-landscape-2026-06',
  description: 'Exhaustive AMF-positioned agent-memory landscape: digest 8 new papers + 3 new repos, cross-cut by dimension, position AMF, adversarially verify load-bearing claims.',
  phases: [
    { title: 'Digest', detail: '8 paper deep-reads + 3 repo reads → structured digests' },
    { title: 'Threats', detail: 'web-scout for competing 2026 taxonomy/survey/framework papers' },
    { title: 'CrossCut', detail: '8 dimension agents synthesize across all systems' },
    { title: 'Position', detail: 'AMF threats / validations / concrete moves for P1-P3' },
    { title: 'Verify', detail: 'adversarially verify load-bearing claims' },
  ],
}

// ---------------------------------------------------------------------------
// Shared context embedded into every agent prompt.
// ---------------------------------------------------------------------------
const PAPERS_DIR = '/Users/alexjiang/workspace/agent-memory-project/amf-experiments/deep-research/papers-2026-06'
const REPO_DIR = '/Users/alexjiang/workspace/agent-memory-project/reference-repo'
const DOCS = '/Users/alexjiang/workspace/agent-memory-project/amf-experiments/docs'

const AMF_CONTEXT = `
AGENT MEMORY FABRIC (AMF) — Alex Jiang's FYP. Position the field RELATIVE TO AMF.
- Central claim (Paper 1, position): an 8 content-tier × 4 engineering-layer COMPLETENESS MATRIX (32 cells).
  8 tiers (cognitive-science grounded): T1 Sensory Buffer, T2 Working Memory, T3 Episodic (STATE MACHINE w/ decay+contradiction),
  T4 Semantic (KG + LLM-Wiki; T4a raw sources / T4b synthesized pages), T5 Procedural (T5a externalized MCP-tools / T5b internalized in model weights),
  T6 Prospective (scheduler/cron), T7 Metamemory (confidence/abstain), T8 Normative (prefs/alignment, never auto-expire).
  4 layers: Storage/Organization, Read/Retrieval, Write/Decision, User/Transparency. Assertion: ANY memory concept maps to a cell.
- Paper 2 (systems): the discrete lifecycle STATE MACHINE — 4 states Active(/Exploring) → Decided(/Committed) → Archived → Expired,
  with explicit transition predicates; both time-based AND contradiction-based transitions. Recently added bitemporal fields (valid_at/invalid_at)
  + cascade contradiction reasoning (CUP-Mem-inspired "bucket bridge").
- Paper 3 (model-native): which protocol behaviors live in MODEL WEIGHTS (T5b) vs prompt vs tool. SFT extraction head, distilled contradiction
  detector, calibrated abstain head, RL-with-memory-utility.
- Differentiators AMF claims: discrete recoverable states (vs continuous decay), contradiction-driven transitions, parameter-driven universality
  (personal volatile + enterprise permanent in one config), file-based transparency (Markdown+Obsidian, no Neo4j), local-first.
- Signature metrics it proposes: SIR (Staleness Intrusion Rate), STA (State Transition Accuracy), AP (Archival Precision), MCT (Maintenance Cost per Transition).
- Storage: Markdown+frontmatter + SQLite sidecar (FTS5 + vectors); KG via [[wikilinks]]. Dogfood testbed: Alex's Quick KG.
`

const SEMINAR = `
SEMINAR TAXONOMY Alex just learned (use as an organizing lens, cross-check against it):
- 4 design elements: (1) Content (prefs/facts/experiences/skills), (2) Strategy (realtime/async/background-scored triggers),
  (3) Storage (plaintext/KV/vector/graph), (4) Retrieval (keyword/semantic/hybrid/temporal).
- 2 paradigms: Framework-embedded (Mem0, Zep) vs App self-contained (OpenClaw, Hermes).
- Mem0 v2→v3: double-write (2 LLM calls/turn) → ADD-only append-log + retrieval-time fusion (~50% cheaper).
- OpenClaw "Dreaming": async 3-phase Light→REM→Deep; 6-signal promotion (freq.24/relevance.30/query-diversity.15/recency.15/cross-day.10/concept-density.06).
- Graphiti/Zep dual-temporal edges (valid_at + invalidated_at). Hermes: SKILL.md + 7-day Curator (active→stale→archived, archive-never-delete, provenance).
- 5 engineering taxes: (1) write discipline/invalidation (hidden failure modes: low-freq-but-critical, time-new-semantically-old, coexist-not-conflict);
  (2) write vs prompt-cache conflict (layered prompt recommended); (3) char vs token cap (char recommended, Hermes 2200/1375);
  (4) embedding migration (dual-write→backfill→switch→archive); (5) agent-authored procedural-memory governance (write/govern separation, provenance, reversibility).
- WeChat debate (Evan): "agent memory is overcomplicated; atomic facts + strong model + multi-turn agentic retrieval already hits SOTA; architecture is engineering noise." Counter-camp: structured/temporal/lifecycle systems. Adjudicate with evidence.
`

const ROSTER = `
SYSTEMS ALREADY ANALYZED (read ${DOCS}/analysis/SYNTHESIS.md + REFERENCE_REPO_ANALYSIS.md + COMPETITIVE_ANALYSIS.md for these; per-system detail in ${DOCS}/analysis/<name>-analysis.md):
GAAMA, HippoRAG, Hindsight, GraphRAG, LightRAG, Cognee, Mem0 (v3 ADD-only), Letta/MemGPT, MemoryOS, CortexGraph, basic-memory, mcp-mem0,
STALE/CUP-Mem (cascade contradiction), Graphiti (temporal KG), A-Mem (Zettelkasten), StageMem (3-stage lifecycle), AMV-L (value-driven tiers), Zep.
Source repos also on disk under ${REPO_DIR}/.
NEW MATERIAL being digested in this run (8 papers + zep + tencentdb-agent-memory + generative-agents) — their digests are provided to cross-cut agents.
`

// ---------------------------------------------------------------------------
const DIGEST_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['name', 'one_liner', 'key_mechanism', 'dimensions', 'numbers', 'placement_8x4', 'amf_relation'],
  properties: {
    name: { type: 'string' },
    aka: { type: 'string' },
    one_liner: { type: 'string' },
    key_mechanism: { type: 'string', description: 'the core novel idea, 2-4 sentences' },
    dimensions: {
      type: 'object',
      additionalProperties: false,
      required: ['storage', 'write_invalidation', 'retrieval', 'lifecycle_forgetting', 'procedural_skills', 'training_model_native', 'evaluation_benchmarks', 'transparency_cost'],
      properties: {
        storage: { type: 'string' },
        write_invalidation: { type: 'string' },
        retrieval: { type: 'string' },
        lifecycle_forgetting: { type: 'string' },
        procedural_skills: { type: 'string' },
        training_model_native: { type: 'string' },
        evaluation_benchmarks: { type: 'string' },
        transparency_cost: { type: 'string' },
      },
    },
    numbers: { type: 'string', description: 'headline quantitative results/claims, with the benchmark name' },
    placement_8x4: { type: 'string', description: 'which AMF tiers/layers this occupies' },
    amf_relation: {
      type: 'object',
      additionalProperties: false,
      required: ['threatens', 'validates', 'borrowable'],
      properties: {
        threatens: { type: 'string', description: 'how it could undercut an AMF novelty claim (or "none")' },
        validates: { type: 'string', description: 'which AMF gap/claim it confirms (or "none")' },
        borrowable: { type: 'string', description: 'concrete mechanism AMF could adopt (or "none")' },
      },
    },
  },
}

const PAPERS = [
  { id: '2602.16313', file: 'MemoryArena_benchmark', focus: 'A memory BENCHMARK (interdependent multi-session agentic tasks, memory-isolated rewards). What does it measure that LoCoMo/LongMemEval/STALE do not? How do SOTA memory systems score? Does it threaten or strengthen AMF\'s eval story (SIR/STA/AP/MCT)?' },
  { id: '2601.22528', file: 'DarwinianMemory_GUI', focus: 'Training-free SELF-REGULATING memory for GUI-agent evolution. What is the self-regulation/selection mechanism (the "Darwinian" part)? How does it forget/promote without training? Compare to AMF state machine + to procedural/skill memory.' },
  { id: '2601.21468', file: 'MemOCR_visual', focus: 'Layout-aware VISUAL memory; 2-stage lifecycle (text drafting + visual priority). How does salience/budget allocation work? Relevance to AMF tiered memory + write-decision layer.' },
  { id: '2601.18510', file: 'JitRL_no-gradient', focus: 'Just-In-Time RL: continual learning via closed-form logit adjustment from a NON-PARAMETRIC memory (no gradient updates). This is procedural/experiential memory shaping behavior at inference. Does it realize AMF\'s T5b (model-native procedural) WITHOUT training? Threat to Paper 3?' },
  { id: '2602.10560', file: 'GRU-Mem_when-to-memorize', focus: 'Gated Recurrent Memory: model learns update-gate + exit-gate (WHEN to write, WHEN to stop). This is a trained WRITE-DECISION policy. Directly relevant to AMF write layer + to the seminar "write discipline" tax + to Paper 3 model-native write.' },
  { id: '2512.18746', file: 'MemEvolve_meta-evolution', focus: 'META-EVOLUTION of the memory SYSTEM itself (encode/store/retrieve/manage modules evolve via feedback). THIS IS A POTENTIAL THREAT to AMF\'s framework-completeness claim — read carefully: does it propose its own taxonomy/lifecycle? How does it differ from a fixed 8x4 matrix + discrete state machine?' },
  { id: '2601.02553', file: 'SimpleMem', focus: 'SimpleMem: deliberately SIMPLE lifelong memory. This embodies the WeChat "memory is overcomplicated" thesis. What is the minimal design, and what does it beat? Strongest evidence for the simplicity camp — adjudicate vs structured systems.' },
  { id: '2604.01007', file: 'Omni-SimpleMem', focus: 'Omni-SimpleMem: autoresearch-guided discovery of lifelong MULTIMODAL memory. How is the design auto-discovered (AutoML-for-memory)? Another threat to hand-designed frameworks like AMF. Compare to MemEvolve.' },
]

const REPOS = [
  { name: 'zep', path: `${REPO_DIR}/zep`, focus: 'Production temporal-KG context platform (Graphiti underneath). Read README + ontology/ + mcp/ + any docs. Dual-temporal edges, <200ms retrieval, Graph RAG. How does it differ from raw Graphiti? Positioning vs AMF (Neo4j infra vs file-based).' },
  { name: 'tencentdb-agent-memory', path: `${REPO_DIR}/tencentdb-agent-memory`, focus: 'High-star Tencent system = OpenClaw/Hermes PLUGIN. Read README + README_CN + SKILL.md + src/. Core tech: symbolic short-term memory (Mermaid symbol compression) + layered long-term memory (personas/scenes). Reported 61% token cut, PersonaMem 48→76%. How does symbolic compression + layering work? Relevance to AMF T2 working-memory + T4 semantic + procedural governance.' },
  { name: 'generative-agents', path: `${REPO_DIR}/generative-agents`, focus: 'Park et al. 2023 — the ACADEMIC PROTOTYPE behind OpenClaw "Dreaming". Read README + reverie/backend_server memory_structures/ code. Memory stream (recency·importance·relevance scoring) + Reflection + Retrieval. This is the citation root for scored-promotion + reflection. Map its mechanisms to AMF and to OpenClaw Dreaming.' },
]

const DIMENSIONS = [
  { key: 'storage', title: 'Storage & Organization', brief: 'flat-entry vs vector vs graph vs hypergraph vs file-based vs symbolic; what topology, what backend; convergence patterns.' },
  { key: 'write_invalidation', title: 'Write Discipline & Invalidation', brief: 'add/merge/drop decision; LLM-judge vs formula-score vs trained-policy vs ADD-only; cascade reasoning; bitemporal supersede; the 3 hidden failure modes; cache tax.' },
  { key: 'retrieval', title: 'Retrieval', brief: 'vector/BM25/hybrid/graph-traversal/PPR/community/temporal/decay-weighted/agentic-multi-turn/rerank; reactive vs proactive injection.' },
  { key: 'lifecycle_forgetting', title: 'Lifecycle, Decay & Forgetting', brief: 'discrete states vs continuous decay vs capacity-overflow vs value-driven vs none; promotion/demotion/eviction/GC; self-regulation; who actually forgets.' },
  { key: 'procedural_skills', title: 'Procedural Memory & Skills', brief: 'SKILL.md, Curator governance, Voyager-style skills, self-evolution, meta-evolution, Darwinian selection; provenance & reversibility.' },
  { key: 'training_model_native', title: 'Model-Native / Trained Memory (T5b)', brief: 'trained write-policy (GRU-Mem), inference-time RL (JitRL), end-to-end memory-agent training, calibration; what is moving prompt→weights; is AMF\'s T5b gap still open?' },
  { key: 'evaluation_benchmarks', title: 'Evaluation & Benchmarks', brief: 'LoCoMo/LongMemEval/STALE/MemoryArena/PersonaMem/BEAM/STATE-Bench; recall-based vs functional/agentic; metrics gaps; the reproducibility complaint from the WeChat thread.' },
  { key: 'transparency_cost', title: 'Transparency, HCI & Cost-Engineering', brief: 'file-readable/auditable vs black-box; prompt-cache tax; char-vs-token caps; embedding migration; token/cost reductions; user agency.' },
]

// ===========================================================================
// PHASE 1 + 2 (run together): digest all new sources + scout for threats
// ===========================================================================
phase('Digest')

const digestThunks = [
  ...PAPERS.map(p => () => agent(
    `${AMF_CONTEXT}\n${SEMINAR}\n\nYou are deep-reading ONE paper to produce a structured digest for an AMF-positioned landscape.\n` +
    `PDF: ${PAPERS_DIR}/${p.id}_${p.file}.pdf (arxiv ${p.id}). Read it with the Read tool — it is a multi-page PDF, so pass the pages parameter (start with pages="1-14" for abstract/intro/method/results; read more pages if the method or results need it). Also INDEX.md in that dir has the abstract.\n` +
    `FOCUS: ${p.focus}\n\n` +
    `Fill every schema field. Be concrete and quantitative. For amf_relation.threatens, be ADVERSARIAL — actively look for how this paper could undercut an AMF novelty claim (framework completeness, state-machine novelty, or T5b model-native gap).`,
    { label: `digest:${p.file}`, phase: 'Digest', schema: DIGEST_SCHEMA }
  )),
  ...REPOS.map(r => () => agent(
    `${AMF_CONTEXT}\n${SEMINAR}\n\nYou are studying ONE codebase/repo to produce a structured digest for an AMF-positioned landscape.\n` +
    `REPO: ${r.path}\n. Read its README (and README_CN/SKILL.md/docs/source as relevant — use Bash ls + Read/Grep). Do NOT read huge data dirs.\n` +
    `FOCUS: ${r.focus}\n\n` +
    `Fill every schema field. Be concrete. For amf_relation.threatens, be adversarial about AMF novelty.`,
    { label: `digest:${r.name}`, phase: 'Digest', schema: DIGEST_SCHEMA }
  )),
]

const THREATS_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['competing_works', 'verdict'],
  properties: {
    competing_works: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['title', 'arxiv_id', 'what_it_proposes', 'why_threat', 'severity'],
        properties: {
          title: { type: 'string' },
          arxiv_id: { type: 'string' },
          what_it_proposes: { type: 'string' },
          why_threat: { type: 'string', description: 'how it overlaps/undercuts AMF\'s framework or taxonomy novelty' },
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
        },
      },
    },
    verdict: { type: 'string', description: 'Is AMF\'s "unified 8x4 completeness framework" claim still defensible in mid-2026? What must it cite/distinguish?' },
  },
}

const threatThunks = [
  () => agent(
    `${AMF_CONTEXT}\n\nYou are an ADVERSARIAL prior-art scout for AMF's Paper 1, whose headline novelty is a "unified 8-tier × 4-layer completeness framework / taxonomy of agent memory."\n` +
    `Use Tavily (find tools via ToolSearch: "select:mcp__tavily__tavily_search,mcp__tavily__tavily_extract") to find 2025-2026 papers that ALSO propose a unifying TAXONOMY, SURVEY, or FRAMEWORK of agent memory — these are the direct novelty threats. ` +
    `Known leads to verify and expand: arxiv 2602.05665 (Graph-based Agent Memory: Taxonomy), 2604.08224 (Externalization in LLM Agents: A Unified Review of Memory/Skills/Protocols), and the "Hu et al. 2025 survey of agent memory systems (forms/functions/dynamics)". Search for more (e.g. "agent memory survey 2026", "taxonomy of LLM agent memory", "cognitive architecture LLM memory framework").\n` +
    `For each, extract what taxonomy/axes it proposes and how it overlaps the 8x4 matrix. Then give a blunt verdict on whether AMF's framework claim survives and what it must distinguish itself against.`,
    { label: 'threats:taxonomy-priorart', phase: 'Threats', schema: THREATS_SCHEMA }
  ),
  () => agent(
    `${AMF_CONTEXT}\n\nYou are an ADVERSARIAL prior-art scout for AMF's Paper 2 (discrete lifecycle STATE MACHINE with explicit transition predicates) and Paper 3 (model-native T5b procedural memory).\n` +
    `Use Tavily (ToolSearch "select:mcp__tavily__tavily_search,mcp__tavily__tavily_extract") to find 2025-2026 work that (a) gives memory items DISCRETE lifecycle STATES with transition rules, or (b) TRAINS the model to perform memory operations (write/forget/extract) — e.g. Memory-R1, "Inside Out", memory-policy training, trained forgetting.\n` +
    `Search e.g. "agent memory lifecycle states forgetting 2026", "reinforcement learning memory management LLM agent", "trained memory policy add update delete". For each, say whether it pre-empts AMF's state-machine or T5b claims. Verdict on both.`,
    { label: 'threats:statemachine-t5b', phase: 'Threats', schema: THREATS_SCHEMA }
  ),
]

const [digests, threats] = await parallel([
  () => parallel(digestThunks),
  () => parallel(threatThunks),
])

const goodDigests = (digests || []).filter(Boolean)
log(`Digested ${goodDigests.length}/${digestThunks.length} new sources; ${(threats||[]).filter(Boolean).length} threat scouts done.`)

// Compact serialization of digests to feed cross-cut agents.
const digestBlocks = goodDigests.map(d =>
  `### ${d.name}${d.aka ? ' (' + d.aka + ')' : ''}\n` +
  `- one_liner: ${d.one_liner}\n- key_mechanism: ${d.key_mechanism}\n` +
  `- storage: ${d.dimensions.storage}\n- write/invalidation: ${d.dimensions.write_invalidation}\n` +
  `- retrieval: ${d.dimensions.retrieval}\n- lifecycle/forgetting: ${d.dimensions.lifecycle_forgetting}\n` +
  `- procedural/skills: ${d.dimensions.procedural_skills}\n- training/model-native: ${d.dimensions.training_model_native}\n` +
  `- eval/benchmarks: ${d.dimensions.evaluation_benchmarks}\n- transparency/cost: ${d.dimensions.transparency_cost}\n` +
  `- numbers: ${d.numbers}\n- 8x4 placement: ${d.placement_8x4}\n` +
  `- vs AMF: threatens=[${d.amf_relation.threatens}] validates=[${d.amf_relation.validates}] borrowable=[${d.amf_relation.borrowable}]`
).join('\n\n')

// ===========================================================================
// PHASE 3: dimension cross-cut
// ===========================================================================
phase('CrossCut')

const DIM_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['dimension', 'markdown_section', 'amf_takeaway'],
  properties: {
    dimension: { type: 'string' },
    markdown_section: { type: 'string', description: 'A complete, citation-rich markdown section (use ### heading). Compare systems concretely, include a small table where useful, name specific mechanisms and numbers. 400-900 words.' },
    amf_takeaway: { type: 'string', description: 'one-paragraph: where AMF sits on this dimension and the single most important implication.' },
  },
}

const dimResults = await parallel(DIMENSIONS.map(dim => () => agent(
  `${AMF_CONTEXT}\n${SEMINAR}\n${ROSTER}\n\n` +
  `You are writing the "${dim.title}" section of an AMF-positioned agent-memory LANDSCAPE (mid-2026).\n` +
  `DIMENSION SCOPE: ${dim.brief}\n\n` +
  `SOURCES:\n(1) Read these consolidated analyses for the ~18 already-studied systems:\n` +
  `   ${DOCS}/analysis/SYNTHESIS.md , ${DOCS}/REFERENCE_REPO_ANALYSIS.md , ${DOCS}/COMPETITIVE_ANALYSIS.md\n` +
  `   (per-system detail available in ${DOCS}/analysis/<name>-analysis.md if you need it).\n` +
  `(2) Digests of the NEW 2026 material (8 papers + 3 repos):\n\n${digestBlocks}\n\n` +
  `Write a complete, comparative, citation-rich markdown section for THIS dimension only. Position AMF honestly within it (where it leads, where it's behind, where it's just a re-skin of prior art). Name systems, mechanisms, and numbers concretely. Avoid hype.`,
  { label: `dim:${dim.key}`, phase: 'CrossCut', schema: DIM_SCHEMA }
)))

const goodDims = dimResults.filter(Boolean)
log(`Wrote ${goodDims.length}/${DIMENSIONS.length} dimension sections.`)

// ===========================================================================
// PHASE 4: AMF positioning synthesis
// ===========================================================================
phase('Position')

const POSITION_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['threats_md', 'validations_md', 'moves_p1', 'moves_p2', 'moves_p3', 'simplicity_debate_md'],
  properties: {
    threats_md: { type: 'string', description: 'markdown: ranked list of works that threaten an AMF novelty claim, with severity and what AMF must do.' },
    validations_md: { type: 'string', description: 'markdown: works/findings that CONFIRM AMF\'s claimed gaps (lifecycle, write-taxonomy, transparency, T5b).' },
    moves_p1: { type: 'string', description: 'concrete moves for Paper 1 (position/framework): what to add/cite/cut. markdown bullets.' },
    moves_p2: { type: 'string', description: 'concrete moves for Paper 2 (systems/state machine). markdown bullets.' },
    moves_p3: { type: 'string', description: 'concrete moves for Paper 3 (model-native T5b). markdown bullets.' },
    simplicity_debate_md: { type: 'string', description: 'markdown: adjudicate the WeChat "memory is overcomplicated" thesis (SimpleMem/Omni-SimpleMem/Evan) vs structured systems, using benchmark evidence. What it means for AMF.' },
  },
}

const dimDigest = goodDims.map(d => `## ${d.dimension}\n${d.amf_takeaway}`).join('\n\n')
const threatsText = (threats || []).filter(Boolean).map(t =>
  `THREAT-SCOUT verdict: ${t.verdict}\n` + (t.competing_works||[]).map(w => `- [${w.severity}] ${w.title} (${w.arxiv_id}): ${w.why_threat}`).join('\n')
).join('\n\n')

const position = await agent(
  `${AMF_CONTEXT}\n${SEMINAR}\n\n` +
  `You are the AMF positioning strategist. Below are (A) per-dimension takeaways from the landscape, (B) adversarial prior-art threat-scout findings, (C) digests of new 2026 work.\n\n` +
  `=== A. DIMENSION TAKEAWAYS ===\n${dimDigest}\n\n` +
  `=== B. PRIOR-ART THREATS ===\n${threatsText}\n\n` +
  `=== C. NEW-WORK DIGESTS ===\n${digestBlocks}\n\n` +
  `Also read the AMF spec for ground truth: ${DOCS}/spec/SPEC.md\n\n` +
  `Produce the positioning synthesis. Be blunt and specific — this drives a real FYP/paper strategy. Rank threats by how much they erode novelty. For each paper (P1/P2/P3) give concrete add/cite/cut/experiment moves. Adjudicate the simplicity debate with evidence.`,
  { label: 'position:amf', phase: 'Position', schema: POSITION_SCHEMA }
)

// ===========================================================================
// PHASE 5: adversarially verify load-bearing claims
// ===========================================================================
phase('Verify')

const VERIFY_SCHEMA = {
  type: 'object', additionalProperties: false,
  required: ['claim', 'verdict', 'evidence', 'recommendation'],
  properties: {
    claim: { type: 'string' },
    verdict: { type: 'string', enum: ['supported', 'partially-supported', 'refuted', 'uncertain'] },
    evidence: { type: 'string', description: 'specific systems/papers/numbers that bear on it; cite arxiv ids where possible' },
    recommendation: { type: 'string', description: 'how AMF should phrase/hedge/strengthen the claim' },
  },
}

const CLAIMS = [
  'No surveyed agent-memory system implements a DISCRETE lifecycle state machine with explicit transition predicates (AMF Paper 2 novelty).',
  'Proactive memory injection is nearly absent across systems (only CortexGraph/Letta partial).',
  'The model-native T5b gap (training the model to perform memory ops natively) is still OPEN — i.e. GRU-Mem / JitRL / Memory-R1 / trained write-policies do NOT already close it.',
  'AMF\'s "unified 8x4 completeness matrix" is a novel framing not already published by a 2025-2026 survey/taxonomy paper.',
  'Reported competitor numbers are accurate as stated: Zep ~94.8% DMR & +18.5% LongMemEval; Mem0 92.5% LoCoMo; TencentDB-Agent-Memory −61% tokens / PersonaMem 48→76%.',
]

const verifications = await parallel(CLAIMS.map(c => () => agent(
  `${AMF_CONTEXT}\n\nADVERSARIALLY verify this load-bearing landscape claim. Try to REFUTE it. Use Tavily (ToolSearch "select:mcp__tavily__tavily_search,mcp__tavily__tavily_extract") and/or read local PDFs in ${PAPERS_DIR} and analyses in ${DOCS}/analysis/. Default to "partially-supported" or "refuted" if you find genuine counter-evidence; only "supported" if it really holds.\n\nCLAIM: ${c}`,
  { label: `verify:${c.slice(0, 32)}`, phase: 'Verify', schema: VERIFY_SCHEMA }
))).then(v => v.filter(Boolean))

log(`Verified ${verifications.length}/${CLAIMS.length} load-bearing claims.`)

return {
  digests: goodDigests,
  threats: (threats || []).filter(Boolean),
  dimensions: goodDims,
  position,
  verifications,
}
