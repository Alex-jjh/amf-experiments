"""Validate + fetch metadata for the reading-list candidates via the arxiv API,
then download PDFs for the valid ones. Skips the 8 already present.
Run: agent-memory-fabric/.venv/bin/python fetch_readinglist.py
"""
import json, os, time
from urllib.request import urlretrieve, Request, urlopen
import arxiv

ALREADY = {"2602.16313","2601.22528","2601.21468","2601.18510",
           "2602.10560","2512.18746","2601.02553","2604.01007"}

# candidate id -> (short label, tier)
CANDS = {
    # Tier 1 — P1 related-work backbone (the crowded-taxonomy lane)
    "2505.00675": ("Du_RethinkingMemory", 1),
    "2512.13564": ("Hu_MemoryAgeOfAgents", 1),
    "2504.15965": ("Huawei_3dim8quadrant", 1),
    "2604.08224": ("Externalization_review", 1),
    # Tier 2 — confirm the P2 moat (state machine / contradiction)
    "2507.03724": ("MemOS_v2", 2),
    "2505.22101": ("MemOS_v1", 2),
    "2605.06527": ("STALE_CUPMem", 2),
    "2501.13956": ("Zep_Graphiti", 2),
    "2506.06326": ("MemoryOS", 2),
    # Tier 2b — P3 prior art (trained / model-native memory)
    "2508.19828": ("Memory-R1", 2),
    "2510.24020": ("FiSCoRe_abstain", 2),
    "2509.25911": ("Mem-alpha", 2),
    "2601.01885": ("AgeMem", 2),
    "2601.05171": ("InsideOut_MemListener", 2),
    "2508.06433": ("Memp_procedural", 2),
    # Tier 3 — other surveys, benchmarks, context
    "2512.23343": ("AIMeetsBrain_survey", 3),
    "2602.05665": ("GraphAgentMemory_taxonomy", 3),
    "2601.09113": ("AIHippocampus_survey", 3),
    "2602.19320": ("AnatomyAgenticMemory", 3),
    "2603.07670": ("Du_temporalscope_survey", 3),
    "2602.06052": ("Huang_substrate_survey", 3),
    "2603.11768": ("GoverningEvolvingMemory_SSGM", 3),
    "2309.02427": ("CoALA", 3),
    "2507.07957": ("MIRIX", 3),
    "2602.22769": ("AMA-Bench", 3),
    "2510.27246": ("BEAM_benchmark", 3),
    "2503.23514": ("LIFESTATE-Bench", 3),
    "2410.10813": ("LongMemEval", 3),
    "2504.14225": ("PersonaMem", 3),
    "2601.07978": ("WolffBennati_CpSQ", 3),
    "2605.23986": ("MemForest", 3),
}

todo = [i for i in CANDS if i not in ALREADY]
client = arxiv.Client(page_size=50, delay_seconds=3.0, num_retries=5)
search = arxiv.Search(id_list=todo)

found = {}
for r in client.results(search):
    sid = r.get_short_id().split("v")[0]
    found[sid] = r

valid, invalid = [], []
records = []
for sid in todo:
    if sid not in found:
        invalid.append(sid)
        continue
    r = found[sid]
    label, tier = CANDS[sid]
    fn = f"{sid}_{label}.pdf"
    rec = {
        "arxiv_id": sid, "version": r.get_short_id(), "label": label, "tier": tier,
        "title": r.title, "authors": [a.name for a in r.authors],
        "published": r.published.isoformat() if r.published else None,
        "primary_category": r.primary_category,
        "abstract": r.summary.replace("\n", " ").strip(),
        "pdf_url": r.pdf_url, "abs_url": r.entry_id, "pdf_file": fn,
    }
    records.append(rec)
    # download PDF
    req = Request(r.pdf_url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        data = urlopen(req, timeout=60).read()
        if data[:4] == b"%PDF":
            open(fn, "wb").write(data)
            valid.append((sid, len(data), r.title[:55]))
        else:
            invalid.append(sid + " (not a PDF)")
    except Exception as e:
        invalid.append(f"{sid} (dl error: {e})")
    time.sleep(1)

# merge into the reading-list manifest (separate from the 8-paper manifest)
json.dump(sorted(records, key=lambda x: (x["tier"], x["arxiv_id"])),
          open("readinglist_manifest.json", "w"), indent=2, ensure_ascii=False)

print(f"Requested {len(todo)} new candidates.")
print(f"Downloaded {len(valid)} PDFs:")
for sid, sz, t in sorted(valid):
    print(f"  {sid}  {sz//1024:>5}KB  {t}")
if invalid:
    print(f"\nINVALID / not found ({len(invalid)}) — likely wrong ID, verify manually:")
    for x in invalid:
        print(f"  {x}")
