"""Batch 3 (2026-06-07): ICML-vol2 + direct-link papers. Titles from arxiv API;
labels auto-slugged for unknown IDs. Skips any already present. Appends to readinglist_manifest.json.
Run: agent-memory-fabric/.venv/bin/python fetch_batch3.py
"""
import json, os, re, time
from urllib.request import Request, urlopen
import arxiv

# id -> (preferred label or None to auto-slug, tier)
WANT = {
    "2603.03296": ("PlugMem", 1),                 # ICML-vol2: plugin memory -> knowledge graph
    "2606.06036": ("MRAgent_GraphMemory", 1),     # ICML-vol2: memory reconstructed not retrieved
    "2602.01869": ("ProcMEM_NonParamPPO", 2),     # ICML-vol2: reusable procedural memory
    "2502.12110": ("A-Mem_paper", 2),             # A-Mem (agentic memory) paper
    "2310.08560": ("MemGPT", 3),                  # MemGPT / virtual context OS
    "2504.19413": ("Mem0_paper", 2),              # Mem0 production memory
    "2605.20833": ("MemGym", 1),                  # unifying long-horizon memory env
    "2305.10250": (None, 3),                      # unknown — slug from title
    "2308.08239": (None, 3),                      # unknown — slug from title
    "2410.14052": (None, 3),                      # unknown — slug from title
}

existing = {f.split("_")[0] for f in os.listdir(".") if f.endswith(".pdf")}
todo = [i for i in WANT if i not in existing]
client = arxiv.Client(page_size=25, delay_seconds=3.0, num_retries=5)
found = {r.get_short_id().split("v")[0]: r for r in client.results(arxiv.Search(id_list=todo))}

def slug(t):
    s = re.sub(r"[^A-Za-z0-9 ]", "", t).strip().split()
    return "_".join(s[:4]) or "paper"

records, valid, invalid = [], [], []
for sid in todo:
    r = found.get(sid)
    if not r:
        invalid.append(sid); continue
    pref, tier = WANT[sid]
    label = pref or slug(r.title)
    fn = f"{sid}_{label}.pdf"
    records.append({
        "arxiv_id": sid, "version": r.get_short_id(), "label": label, "tier": tier,
        "title": r.title, "authors": [a.name for a in r.authors],
        "published": r.published.isoformat() if r.published else None,
        "primary_category": r.primary_category,
        "abstract": r.summary.replace("\n", " ").strip(),
        "pdf_url": r.pdf_url, "abs_url": r.entry_id, "pdf_file": fn,
    })
    try:
        data = urlopen(Request(r.pdf_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        if data[:4] == b"%PDF":
            open(fn, "wb").write(data); valid.append((sid, len(data), label, r.title[:48]))
        else:
            invalid.append(sid + " (not PDF)")
    except Exception as e:
        invalid.append(f"{sid} ({e})")
    time.sleep(1)

# append to readinglist manifest
ml = "readinglist_manifest.json"
prev = json.load(open(ml)) if os.path.exists(ml) else []
seen = {r["arxiv_id"] for r in prev}
prev += [r for r in records if r["arxiv_id"] not in seen]
json.dump(sorted(prev, key=lambda x: (x.get("tier", 9), x["arxiv_id"])), open(ml, "w"), indent=2, ensure_ascii=False)

print(f"Requested {len(todo)}; downloaded {len(valid)}:")
for sid, sz, lab, t in sorted(valid):
    print(f"  {sid}  {sz//1024:>5}KB  {lab:<22} {t}")
if invalid:
    print("INVALID/not found:", invalid)
