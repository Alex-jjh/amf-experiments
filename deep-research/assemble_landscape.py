"""Assemble LANDSCAPE_2026-06.md from workflow JSON + repaired sections."""
import json

d = json.load(open('_landscape_raw.json'))
writedim = open('_writedim.md').read().strip()
position = open('_position.md').read().strip()

# Order dimension sections logically (the write-discipline one was repaired separately).
DIM_ORDER = ['Storage', 'Write Discipline', 'Retrieval', 'Lifecycle', 'Procedural',
             'Model-Native', 'Evaluation', 'Transparency']

dims = {x['dimension']: x['markdown_section'] for x in d['dimensions']}

def find_dim(key):
    for full, md in dims.items():
        if key.lower() in full.lower():
            return md
    return None

L = []
L.append("# Agent-Memory Landscape (mid-2026) — AMF-Positioned\n")
L.append("*Generated 2026-06-06 from a 27-agent research workflow over 23 reference repos + 8 fresh arxiv papers + seminar notes, "
         "with an adversarial prior-art scout and a 5-claim verification pass. "
         "Lens: where Agent Memory Fabric (AMF) sits, what's defensible, what's pre-empted.*\n")
L.append("> **Methodology note.** Source material: `reference-repo/` (23 systems), `deep-research/papers-2026-06/` (8 PDFs + metadata), "
         "`docs/analysis/` (existing per-system analyses), and the 2026-06 seminar notes. "
         "Every load-bearing claim below was put through an adversarial verifier (see §6); several original AMF novelty claims did **not** survive and are flagged.\n")

L.append("---\n")
L.append("## Executive Summary\n")
L.append(
"The agent-memory field in mid-2026 has three notable shifts since AMF's design was locked:\n\n"
"1. **The taxonomy/framework lane is saturated.** At least 6–7 competing unifying surveys exist (Hu et al. 2512.13564, Du et al. 2505.00675, AI-Meets-Brain 2512.23343, Externalization 2604.08224, Anatomy 2602.19320, …). AMF's \"unified 8×4 completeness matrix\" is **no longer novel as a taxonomy** — but is defensible as a *gap-diagnostic* instrument that exposes empty cells (T7 Metamemory, T8 Normative, the Transparency layer) the others can't express.\n"
"2. **The simplicity camp is winning on recall.** SimpleMem (no lifecycle, no graph) beats Mem0/A-Mem on LoCoMo F1 at **30× lower cost**; Omni-SimpleMem *auto-discovers* a memory design (+411% LoCoMo F1). Vendor headline numbers (Mem0 92.5%, Zep 94.8%) collapse under independent eval (Mem0 ~49%, Zep ~64% on LongMemEval). **AMF must stop competing on recall accuracy.**\n"
"3. **The real frontier moved to *use* and *training*.** MemoryArena shows every system — structured or simple — collapses to ~0–23% task success when memory must *drive future action* across causally-dependent sessions. Meanwhile write-decisions and memory ops are moving into model weights (Memory-R1, GRU-Mem, PMD) or into decoding-time logit steering (JitRL, gradient-free, 30× cheaper).\n\n"
"**AMF's surviving defensible core** is a *single integrated system*: a discrete, **recoverable**, predicate-driven 4-state lifecycle machine unifying **time-decay AND contradiction** transitions, on a local-first human-editable Markdown substrate, with the **Transparency layer as a first-class axis**, instrumented by four novel metrics (**SIR/STA/AP/MCT**), and proven on the **recall-vs-use / belief-drift** failure the simplicity camp can't touch. Biggest risk: **AMF still has zero published numbers** while the frontier ships measured wins.\n")

L.append("---\n")
L.append("## 1. Field Taxonomy — Two Paradigms × Four Design Elements\n")
L.append(
"Organizing lens (from the 2026 seminar), with every system on disk placed:\n\n"
"- **4 design elements:** *Content* (prefs/facts/experiences/skills) · *Strategy* (realtime / async / background-scored triggers) · *Storage* (plaintext / KV / vector / graph / hypergraph / symbolic) · *Retrieval* (keyword / semantic / hybrid / temporal / agentic-multi-turn).\n"
"- **2 architecture paradigms:** *Framework-embedded* (memory bound into the agent/LLM loop with built-in write/read/manage — **Mem0, Zep/Graphiti, Letta, Cognee, MemoryOS**) vs *App self-contained* (the app owns the lifecycle, no SDK lock-in — **OpenClaw, Hermes, basic-memory, TencentDB-Agent-Memory, AMF**).\n\n"
"| System | Paradigm | Storage | Retrieval | Lifecycle | Notable 2026 fact |\n"
"|---|---|---|---|---|---|\n"
"| Mem0 v3 | Framework | vector+SQLite | hybrid+entity | none (OSS) | ADD-only append-log + retrieval-time fusion |\n"
"| Zep/Graphiti | Framework | Neo4j+PG | graph+temporal | bitemporal invalidate | <200ms; valid_at/invalid_at; CE deprecated |\n"
"| Letta/MemGPT | Framework | PG+pgvector | hybrid RRF | sleep-time consolidation | proactive block rewriting |\n"
"| MemoryOS | Framework | Chroma+JSON | 3-tier parallel | heat + LFU eviction | one of only 2 OSS systems that decays |\n"
"| CortexGraph | App/file | JSONL/SQLite+Obsidian | decay-weighted | power-law + promote/forget | discrete status enum {active/promoted/archived} |\n"
"| OpenClaw | App/file | MD + SQLite(FTS5+vec) | hybrid | Dreaming (Light→REM→Deep) | 6-signal scored promotion |\n"
"| Hermes | App/file | own store | hybrid | Curator (active→stale→archived) | SKILL.md, char caps 2200/1375 |\n"
"| TencentDB-Agent-Mem | App/plugin | MD+sqlite-vec | drill-down | L1.5 task gate | symbolic (Mermaid) WM; −61% tokens |\n"
"| basic-memory | App/file | MD + SQLite | FTS+permalink | none | Markdown as source of truth |\n"
"| SimpleMem | App | JSONL atomic | set-union, k≈3 | none | +F1 over Mem0 @ 30× cheaper |\n"
"| **AMF** | **App/file** | **MD+frontmatter + SQLite** | **hybrid + proactive gateway** | **4-state recoverable FSM** | **time+contradiction transitions, SIR/STA/AP/MCT** |\n")

L.append("---\n")
L.append("## 2. The Dimensions\n")
L.append("Eight cross-cutting dimensions, each positioning AMF honestly. Content tiers referenced as T1–T8; engineering layers as Storage / Read / Write / Transparency.\n")

# Stitch dimension sections in logical order; insert repaired write-discipline section.
emitted = set()
order_map = [
    ('Storage', None),
    ('Write Discipline', writedim),   # repaired
    ('Retrieval', None),
    ('Lifecycle', None),
    ('Procedural', None),
    ('Model-Native', None),
    ('Evaluation', None),
    ('Transparency', None),
]
for key, override in order_map:
    if override:
        L.append("\n" + override.strip() + "\n")
    else:
        md = find_dim(key)
        if md:
            L.append("\n" + md.strip() + "\n")

L.append("---\n")
L.append("## 3. The 8 New Papers (2026) — Per-Paper Digest\n")
L.append("Downloaded to `papers-2026-06/`; full metadata in `INDEX.md`. Each digest reads the paper *adversarially* against AMF.\n")
# only the 8 papers (not the 3 repos) here; repos go in section 4
PAPER_NAMES = ['MemoryArena', 'Darwinian', 'MemOCR', 'JitRL', 'GRU-Mem', 'MemEvolve', 'SimpleMem', 'Omni-SimpleMem']
REPO_NAMES = ['Zep', 'TencentDB', 'Generative Agents']
def emit_digest(x):
    r = x['amf_relation']
    s = []
    s.append(f"### {x['name']}")
    if x.get('aka'): s.append(f"*{x['aka']}*\n")
    s.append(f"**TL;DR.** {x['one_liner']}\n")
    s.append(f"**Key mechanism.** {x['key_mechanism']}\n")
    s.append(f"**Numbers.** {x['numbers']}\n")
    s.append(f"**8×4 placement.** {x['placement_8x4']}\n")
    s.append(f"**vs AMF — threatens:** {r['threatens']}\n")
    s.append(f"**vs AMF — validates:** {r['validates']}\n")
    s.append(f"**vs AMF — borrowable:** {r['borrowable']}\n")
    return "\n".join(s)

for x in d['digests']:
    if any(n.lower() in x['name'].lower() for n in PAPER_NAMES):
        L.append("\n" + emit_digest(x) + "\n")

L.append("---\n")
L.append("## 4. The 3 New Repos — Per-System Digest\n")
for x in d['digests']:
    if any(n.lower() in x['name'].lower() for n in REPO_NAMES):
        L.append("\n" + emit_digest(x) + "\n")

L.append("---\n")
L.append("## 5. AMF Positioning — Threats, Validations, Moves\n")
L.append("*The strategic core of this document. Synthesized from the adversarial prior-art scout + the per-dimension takeaways.*\n")
L.append("\n" + position.strip() + "\n")

L.append("---\n")
L.append("## 6. Adversarial Verification of Load-Bearing Claims\n")
L.append("Each original AMF/landscape claim was given to an independent verifier instructed to **refute** it. Verdicts below; full evidence in `_landscape_raw.json`.\n")
for v in d['verifications']:
    L.append(f"\n### Claim: {v['claim']}")
    L.append(f"**Verdict: `{v['verdict'].upper()}`**\n")
    L.append(f"**Evidence.** {v['evidence']}\n")
    L.append(f"**Recommendation.** {v['recommendation']}\n")

L.append("---\n")
L.append("## 7. Prior-Art Threat Register (from the scout)\n")
L.append("Direct novelty threats surfaced by the adversarial scout (verify ids marked *unconfirmed* before citing):\n")
for t in d['threats']:
    L.append(f"\n**Scout verdict.** {t['verdict']}\n")
    for w in t.get('competing_works', []):
        L.append(f"- **[{w['severity']}]** {w['title']} (`{w['arxiv_id']}`) — {w['why_threat']}")

out = "\n".join(L)
open('LANDSCAPE_2026-06.md', 'w').write(out)
print(f"Wrote LANDSCAPE_2026-06.md — {len(out):,} chars, {out.count(chr(10)):,} lines")
print(f"Dimensions emitted: {len([1 for k,o in order_map if o or find_dim(k)])}/8")
print(f"Digests: {len(d['digests'])}  Verifications: {len(d['verifications'])}  Threat-scouts: {len(d['threats'])}")
