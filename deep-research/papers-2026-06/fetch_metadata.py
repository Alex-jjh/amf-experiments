"""Pull clean metadata for the 2026-06 seminar/ICML paper batch via the arxiv API.

Run: agent-memory-fabric/.venv/bin/python fetch_metadata.py
Writes: manifest.json + INDEX.md alongside the downloaded PDFs.
"""
import json
import arxiv

# arxiv_id -> short local label (matches the downloaded PDF filenames)
PAPERS = {
    "2602.16313": "MemoryArena_benchmark",
    "2601.22528": "DarwinianMemory_GUI",
    "2601.21468": "MemOCR_visual",
    "2601.18510": "JitRL_no-gradient",
    "2602.10560": "GRU-Mem_when-to-memorize",
    "2512.18746": "MemEvolve_meta-evolution",
    "2601.02553": "SimpleMem",
    "2604.01007": "Omni-SimpleMem",
}

client = arxiv.Client(page_size=25, delay_seconds=3.0, num_retries=5)
search = arxiv.Search(id_list=list(PAPERS.keys()))

records = []
for r in client.results(search):
    short_id = r.get_short_id().split("v")[0]
    records.append({
        "arxiv_id": short_id,
        "version": r.get_short_id(),
        "label": PAPERS.get(short_id, ""),
        "title": r.title,
        "authors": [a.name for a in r.authors],
        "published": r.published.isoformat() if r.published else None,
        "updated": r.updated.isoformat() if r.updated else None,
        "primary_category": r.primary_category,
        "categories": r.categories,
        "abstract": r.summary.replace("\n", " ").strip(),
        "pdf_url": r.pdf_url,
        "abs_url": r.entry_id,
        "pdf_file": f"{short_id}_{PAPERS.get(short_id,'')}.pdf",
    })

# keep the order we requested them in
order = {k: i for i, k in enumerate(PAPERS)}
records.sort(key=lambda x: order.get(x["arxiv_id"], 999))

with open("manifest.json", "w") as f:
    json.dump(records, f, indent=2, ensure_ascii=False)

lines = ["# 2026-06 Paper Batch — Metadata Index", ""]
lines.append("Downloaded from arxiv (seminar references + ICML-memory list). "
             "PDFs in this directory; metadata via the `arxiv` PyPI package.\n")
for rec in records:
    lines.append(f"## {rec['title']}")
    lines.append(f"- **arxiv**: [{rec['version']}]({rec['abs_url']}) · "
                 f"`{rec['primary_category']}` · published {rec['published'][:10]}")
    auth = ", ".join(rec["authors"][:6]) + (" et al." if len(rec["authors"]) > 6 else "")
    lines.append(f"- **authors**: {auth}")
    lines.append(f"- **pdf**: `{rec['pdf_file']}`")
    lines.append(f"- **abstract**: {rec['abstract']}")
    lines.append("")

with open("INDEX.md", "w") as f:
    f.write("\n".join(lines))

print(f"Wrote manifest.json and INDEX.md for {len(records)} papers.")
for rec in records:
    print(f"  {rec['arxiv_id']}  {rec['title'][:60]}")
