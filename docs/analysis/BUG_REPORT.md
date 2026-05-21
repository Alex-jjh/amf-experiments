# Agent Memory Fabric — Comprehensive Bug Report

*Generated: 2026-05-21 | Scope: full source tree + Sprint 9–14 additions + benchmark harness*

This report consolidates two passes:
- **Pass A** — review of the core engine, scorer, lifecycle, write router, harness, metrics, and the `results_20260520_220705.json` artifact.
- **Pass B** — review of the new code introduced by commit `86b7896` ("Phase 2 — Sprint 9-14"): MemoryManifest, SecretScanner, LLMReranker, AsyncWritePipeline, QueryExpander, ProcedureGC, MCP server, MemoryLens.

Severity levels:
- **S1 (blocker)** — guarantees broken / unusable behavior, will invalidate Paper 1 results
- **S2 (major)** — a meaningful subsystem is silently degraded
- **S3 (minor)** — correctness or cleanliness issue, low blast radius

---

## TL;DR

The previous results JSON (`results_20260520_220705.json`) is **stale** — it was written ≈80 minutes before the metrics fix in commit `12599a3`, so its `precision@5=0 / recall@5=1.0 / SIR=0` numbers are pre-fix garbage. **However**, the same experiment re-run today would still not produce paper-quality results because:

1. **Conditions don't actually diverge** — `WriteRouter` ignores `existing_node`, `engine.write()` ignores the `operation` argument, so REPLACE / SYNTHESIZE / EXPIRE are dead code paths in all conditions.
2. **Recency is broken in `ebbinghaus` mode** — `decay.ebbinghaus_decay` hard-codes `stability = strength * 24h` and ignores `half_life_days`. So the `LifecycleCondition` setting `half_life_days=14.0` does nothing.
3. **Evaluation phase mutates state** — `engine.search()` calls `node.touch()` on every retrieved node, contaminating recency for subsequent queries in the same evaluation pass. Question order silently affects results.
4. **Two new gates can erase memories silently** — `SecretScanner` raises `SecretDetectedError` (uncaught by the harness) and `ProcedureGC` deletes nodes from inside `update_confidence` *while computing a return value that still references the deleted node*.
5. **SIR is unmeasurable** — `mark_stale()` is never called from the LoCoMo path, so `_stale_ids = {}` always, and SIR is structurally pinned to 0 across all conditions.

Until these are fixed, the four-condition ablation will still look like it does now: identical numbers across conditions.

---

## S1 — Blocker bugs (will invalidate experiment results)

### B1. `engine._write_inner` swallows the `operation` argument; router branches are dead

**File**: `src/agent_memory_fabric/core/engine.py:108-138`

```python
op = self.write_router.classify(content, existing_hashes=self._content_hashes)
if op is None:
    return None

if operation:
    op = WriteOperation(operation) if isinstance(operation, str) else operation

# `op` never used again — code falls through to plain MemoryNode(...)
```

`WriteRouter.execute()` (with REPLACE / SYNTHESIZE / EXPIRE branches) is never invoked from the engine. In the experiment this means *no condition ever performs replace / expire on contradicting facts*, so `flat`, `continuous_decay`, `lifecycle`, `semantic_lifecycle` all keep accumulating duplicates identically.

**Confirmation**: in `experiment_output.log`, `memory_size = 419` for **all four conditions** — they share an identical write path.

---

### B2. `WriteRouter.classify` declares `existing_node` but never reads it

**File**: `src/agent_memory_fabric/write/router.py:43-55`

The signature says "if existing_node provided, check contradiction" but the body only does hash dedup and returns APPEND. Combined with B1, the supposed "contradiction → REPLACE" path doesn't exist anywhere in the codebase except as an LLM call inside `SemanticLifecycleCondition` (which has its own bugs — see B6).

---

### B3. `MultiSignalScorer` ignores `half_life_days` in Ebbinghaus mode

**File**: `src/agent_memory_fabric/lifecycle/decay.py:16-20` × `src/agent_memory_fabric/read/scorer.py:119-124`

```python
def ebbinghaus_decay(hours_since_access, strength=1.0):
    stability = strength * 24.0   # <- always 24h, never reads half_life
    return math.exp(-max(0.0, hours_since_access) / stability)
```

`scorer.py` passes `half_life_hours=self.decay_config.half_life_days * 24.0` — but only `exponential_decay` reads it. `ebbinghaus_decay` and `power_law_decay` silently throw it away. So the `LifecycleCondition` configuration `half_life_days=14.0` is a **placebo**.

Practical effect: every node back-dated more than ≈3 days has `recency ≈ exp(-72/24) ≈ 0.05` regardless of condition config, so the recency signal collapses to noise across all "lifecycle"-flavored conditions.

---

### B4. `engine.search` mutates state during evaluation → results depend on question order

**File**: `src/agent_memory_fabric/core/engine.py:354-359`

```python
for sm in scored[:top_k]:
    sm.node.touch()                                          # last_accessed = now
    self.markdown_store.write(sm.node)                       # rewrite YAML
    self.sqlite_store.upsert_node(sm.node, content=...)      # re-index FTS
    results.append(sm.node)
```

In the LoCoMo evaluation pass, **each retrieved node has its `last_accessed` reset to "now" and `access_count` incremented**. Subsequent questions see different recency/frequency signals than earlier questions. The metric per question is therefore not independent.

This also slows the harness: every query writes 5 markdown files and re-indexes 5 FTS rows, even when the test only wants to read.

**Fix**: add `read_only=True` to `engine.search` (or have `harness.evaluate_question` go through a no-mutate code path).

---

### B5. SIR (Staleness Intrusion Rate) is structurally always 0

**File**: `benchmarks/harness.py:117-123`, `134-145`

```python
def mark_stale(self, node_ids: set[str]) -> None:
    self._stale_ids.update(node_ids)
```

Nothing in the LoCoMo loader (`run_experiment.py:197-254`) ever calls `mark_stale`. The harness's only fallback is `question.stale_memory_ids` — an empty set on every `EvalQuestion` LoCoMo produces. So `staleness_intrusion_rate(...)` always sees `stale_node_ids = ∅` and returns `0.0`.

This is the single metric Paper 1's hypothesis is *built around* ("lifecycle reduces SIR vs continuous decay"). It cannot currently be measured at all.

**Fix**: derive stale nodes from LoCoMo's `category=5` (knowledge_update) where the answer text changes between sessions; mark superseded `dia_id`s as stale before evaluation.

---

### B6. SemanticLifecycleCondition contradiction detection picks "first 20 nodes by disk order"

**File**: `src/agent_memory_fabric/llm/contradiction.py:30-60` × `src/agent_memory_fabric/core/engine.py:228`

`engine.detect_and_archive_contradictions` calls `detect_contradictions(new_content, active_nodes, provider)` *without* passing `embedding_provider` or `sqlite_store`. So `_select_candidates_by_similarity` short-circuits to `existing_nodes[:max_comparisons]` — i.e. **20 arbitrary nodes** chosen by `markdown_store.list_all()` traversal order.

Combined with the harness running `ingest_with_contradiction_check` *before* `engine.write()` (`benchmarks/harness.py:99-100`), the semantic_lifecycle condition is effectively making 20 random LLM calls per turn that almost never hit the relevant memory. This explains the 2632.7s wall-clock + lower QA accuracy than even `flat`.

**Fix**: thread `embedding_provider` and `sqlite_store` through `engine.detect_and_archive_contradictions` → `detect_contradictions`.

---

### B7. FTS query sanitizer drops most LoCoMo queries to empty string

**File**: `src/agent_memory_fabric/storage/sqlite_store.py:162-173`

```python
cleaned = "".join(c for c in t if c.isalnum() or c in "-_")
```

Strips apostrophes, slashes, accented chars. LoCoMo questions like `"Where did Caroline's mom move to?"` become `["Where", "did", "Carolines", "mom", "move", "to"]` — already not great, but for shorter questions like `"7 May 2023?"` you can end up with all-numeric tokens and `_prepare_fts_query` returns `"7" OR "May" OR "2023"` which FTS5 may match nothing useful. Worse, multi-word questions with mostly punctuation collapse to empty → empty `fts_results` → `bm25_norm = 0` everywhere → ranking falls back to recency, which (per B3) is also broken.

This is the most likely root cause of `precision@5 = 0` across all conditions and categories in the saved results JSON.

---

### B8. SecretScanner gate raises uncaught exception inside the write loop

**File**: `src/agent_memory_fabric/core/engine.py:108-110` (new in `86b7896`)

```python
secret_matches = scan_for_secrets(content)
if secret_matches:
    raise SecretDetectedError(secret_matches)
```

`harness.ingest_session` does **not** catch `SecretDetectedError`. A single LoCoMo turn that contains an unfortunate token sequence (e.g. a fake API-key-looking string, or the AWS pattern `AKIA...`) will abort the entire session ingestion and skip every subsequent turn for that condition, biasing `memory_size` downward only for whichever condition happens to be running at the moment.

The regex set is also too aggressive: `generic-api-key-assignment` matches any sentence containing `api_key = "long_string"` even in plain prose; `database-url-password` matches any URL with `:` and `@`; `private-key` matches the literal phrase `BEGIN PRIVATE KEY` even when quoted in a docstring or chat about cryptography.

**Fix**: either catch `SecretDetectedError` at the harness level and log+skip the single turn, or change `_write_inner` to redact + flag rather than raise.

---

### B9. ProcedureGC deletes a node from inside `update_confidence`, then continues to use it

**File**: `src/agent_memory_fabric/core/engine.py:321-333` (new in `86b7896`)

```python
# Procedure auto-delete: 3+ failures with 0 successes
from agent_memory_fabric.lifecycle.procedure_gc import should_auto_delete
if should_auto_delete(node):
    self.markdown_store.delete(node.id)
    self.sqlite_store.delete_node(node.id)
    return None

self.markdown_store.write(node)
self.sqlite_store.upsert_node(node, content=node.content)
return node
```

After the GC branch, `update_confidence` returns `None`, but **the caller already received the alpha/beta updates in memory and wrote them via `node.confidence_alpha = conf.alpha`**. There is no rollback — if a downstream caller (e.g. `AntiPatternTracker`) holds the node reference, it now sees alpha/beta updated for a node that no longer exists in the store. Worse, the `_content_hashes` set is **not invalidated** on delete; subsequent identical content writes will be wrongly rejected as duplicates of a node that's gone.

**Fix**: invalidate `self._content_hashes.discard(compute_hash(node.content))` on GC; or move GC out of `update_confidence` into `run_transitions`.

---

### B10. AsyncWritePipeline races on `_turn_buffer` and `mark_extracted`

**File**: `src/agent_memory_fabric/write/async_pipeline.py:65-90`

```python
def _run_background(self):
    try:
        created_ids = self._pipeline._run_extraction()
        self._pipeline.trigger.mark_extracted()
        self._pipeline._turn_buffer.clear()      # <- not under self._lock
```

`schedule_turn` holds `self._lock` while appending to `_turn_buffer` and calling `should_extract`. The background thread *also* mutates `_turn_buffer` (`_run_extraction` calls `self._turn_buffer.clear()` inside, plus the `clear()` here). If a new `schedule_turn` arrives at the exact moment background `_run_extraction` is finishing, the new turn can be silently dropped — the new turn appends to `_turn_buffer` after `_pipeline._turn_buffer.clear()` but is then "promoted" via `_pending_after`, except the promotion only fires if `should_extract` was already True.

Also: `self._thread = threading.Thread(...)` is reassigned without joining the previous thread, so `flush()`'s `if self._thread and self._thread.is_alive(): join(timeout=...)` may join a thread that's not the actual current worker.

**Fix**: protect *all* `_turn_buffer` mutations with `self._lock`; track the worker thread in a list; remove the redundant `clear()` in `_run_background` (the inner `_run_extraction` already clears).

---

## S2 — Major degradations (subsystem partially functional)

### B11. Conditions silently share decay model: `recency` stays in pipeline even for `flat`

**File**: `benchmarks/conditions.py:52-66` × `src/.../read/scorer.py:145-160`

`FlatMemoryCondition` sets `half_life_days=99999.0`, which only matters for `exponential` mode, but `MultiSignalScorer.score` *always* applies recency × `weights.recency=0.15`. Combined with B3, the actual ranking that the four conditions produce is closer than the design implies. It's plausible flat ≈ continuous_decay ≈ lifecycle within statistical noise simply because they share the same `MultiSignalScorer` weights.

**Fix**: have `FlatMemoryCondition` zero out `weights.recency` (or pass an `exponential` model with cap), and add an explicit "naive scorer" baseline that uses BM25 only.

---

### B12. `MarkdownStore` filename collisions silently truncate corpus

**File**: `src/agent_memory_fabric/storage/markdown.py:47-56` × `extractor.generate_name`

Filename = `_sanitize_path_component(node.name)`; `node.name` defaults to `generate_name(content)` which takes the first 5 words. Many LoCoMo turns share opening words (`"hey-mel-good-to"`, `"hey-mel-hows-it"`), and **all** repeat-prefix files collide — `os.replace` overwrites silently. This is consistent with the observed `memory_size=419` (much smaller than expected ~340/session × 19 sessions ≈ 6,000 with conservative filtering, or even ~1,000 after dedup).

The diff in commit `86b7896` adds 200+ committed `.md` files in `vault_continuous_decay/_global/` like `caroline-hey-mel-good-to.md`, `caroline-hey-mel-hows-it.md` — file names alone show the collision footprint.

**Fix**: append a short hash or `node.id[-8:]` to the filename.

---

### B13. `MemoryManifest` cache is non-invalidating and per-instance

**File**: `src/agent_memory_fabric/read/manifest.py:45-55`

```python
def generate_cached(self, nodes):
    if self._cache is not None and (now - self._cache_time) < self._cache_ttl:
        return self._cache    # <- ignores `nodes` param entirely
```

Once cached, the manifest is returned for **any** subsequent `nodes` argument for 60 seconds, even if scope/project differs. `AMFOrchestrator` stores a single `self._manifest = MemoryManifest()` and calls `get_manifest(scope=...)` from anywhere, so a cached "global" manifest is returned for project queries until TTL expires.

Also: `_format_entry` calls `node.modified.strftime("%Y-%m-%d %H:%M")` — `modified` is timezone-aware UTC, but the format produces no timezone marker, so the manifest reads as wall-clock-of-server which is misleading in a multi-region deployment.

**Fix**: hash `nodes` (or include scope in cache key), or skip cache when scope is provided.

---

### B14. `WritePipeline` re-generates manifest on every chunk, scanning the entire vault

**File**: `src/agent_memory_fabric/write/write_pipeline.py:104-117, 169-176`

```python
def _run_extraction(self):
    ...
    existing_manifest = self._generate_manifest()    # <- once per extraction
    for chunk in chunks:
        ...

def _generate_manifest(self):
    nodes = [n for n in self.engine.markdown_store.list_all() if n.is_retrievable()]
    ...
    manifest = MemoryManifest(max_lines=50)          # <- new instance every call
    return manifest.generate(nodes)
```

`markdown_store.list_all()` does an `rglob("*.md")` over the entire vault. With 419+ markdown files (or 6,000 if B12 is fixed) this is `O(n)` IO **on every extraction trigger**. Result: the AsyncWritePipeline benefit is mostly burned by manifest regeneration. Worse — `MemoryManifest` is instantiated fresh, so its TTL cache is useless inside the pipeline.

**Fix**: pass the orchestrator's shared `MemoryManifest` (with the cache fix from B13) into the pipeline, or precompute manifest once per ingestion session.

---

### B15. `LLMReranker._llm_select` silently returns truncated results when the LLM returns IDs that don't match any candidate

**File**: `src/agent_memory_fabric/read/reranker.py:69-74`

```python
selected_ids = self._parse_response(response)
if not selected_ids:
    return self._fallback(candidates)
id_to_sm = {sm.node.id: sm for sm in candidates}
result = [id_to_sm[sid] for sid in selected_ids if sid in id_to_sm]
return result if result else self._fallback(candidates)
```

If the LLM hallucinates IDs (likely on Haiku because IDs are 36-char UUIDs), `result` may be partial — e.g. 2 out of 5 — and is returned as-is, not padded back from the fallback list. The downstream pipeline (`gateway.retrieve` line 139-140) then proceeds with fewer than `top_k` candidates, breaking the "always return up to top_k" contract that boosters and tier assignment rely on.

Also, `_RERANKER_USER` template uses doubled braces `{{"selected_memories": [...]}}` which is **fine for system prompt** (it's `_RERANKER_SYSTEM`), but the same JSON pattern appears un-escaped in the LLM example output — the LLM is being asked to return strings shaped like Python format placeholders, which can confuse small models.

**Fix**: pad `result` with the algorithmic top of `candidates` to maintain `top_k` length; tighten parsing or use structured output / tool use.

---

### B16. `QueryExpander` leaks state across conversations / experiments

**File**: `src/agent_memory_fabric/read/query_expansion.py:24-28`

```python
self._prior_user: str | None = None
self._prior_assistant: str | None = None
```

`AMFOrchestrator` instantiates a single `QueryExpander` and never resets it. If two different LoCoMo entries are processed by the same orchestrator, the prior turn from entry 0 leaks into entry 1's first short query. This silently inflates retrieval recall for the first short question of every "new conversation" because we're searching with semantically unrelated context tacked on.

The expansion logic itself also doubles the query length for any ≤3-word query by injecting both `_prior_user` *and* `_prior_assistant` (line 34-37). For Bedrock cost: `gateway.retrieve` uses this expanded string for FTS5 → `_prepare_fts_query` ORs all the tokens together, dramatically increasing recall but tanking precision.

**Fix**: add `reset()` and call it on `on_session_end()`; cap context to one of user/assistant.

---

### B17. `update_confidence` writes node twice (line 318 + ProcedureGC branch already wrote)

**File**: `src/agent_memory_fabric/core/engine.py:282-333`

After `BetaConfidence.record_outcome`, the function:
1. (maybe) calls `state_machine.transition` and updates `node.modified`
2. If ProcedureGC fires, deletes & returns None
3. Otherwise: writes markdown + sqlite

But **before** step 2, if step 1 fired a state transition, `node.modified` was set but the node hasn't been persisted yet. ProcedureGC then deletes it. So a transitioned-but-not-yet-persisted node disappears with its transition recorded only in memory. Edge case but real for nodes oscillating near their decay threshold.

---

### B18. `MemoryLens._conflict_rate` can compare a node against itself

**File**: `src/agent_memory_fabric/eval/memory_lens.py:179-184`

```python
indices = list(range(len(nodes)))
random.shuffle(indices)
for i in range(min(15, len(indices) - 1)):
    pairs.append((indices[i], indices[i + 1]))
```

After shuffle, the loop pairs `indices[i]` with `indices[i+1]` — these are different *indices* but only because `random.shuffle` returns a permutation. There's no guarantee about content uniqueness, but worse: if `nodes` has duplicates (very likely given B12 collisions, plus the LoCoMo data has repeated greetings), the LLM ends up judging "Hey Mel!" vs "Hey Mel!" as not conflicting — fine — but also generic chitchat is what dominates the corpus, so `conflict_rate` becomes meaningless noise rather than measuring real factual conflicts.

`random.shuffle` is also seeded by global RNG → no determinism in the conflict score across runs.

**Fix**: pair only nodes with non-trivial content (filter by length / type); seed local RNG.

---

### B19. `SQLiteStore` connection is shared across threads but not protected for writes

**File**: `src/agent_memory_fabric/storage/sqlite_store.py:64`

The `check_same_thread=False` flag was added in commit `86b7896` to enable AsyncWritePipeline. SQLite with WAL allows concurrent reads but not concurrent writes. The `_get_conn` returns the **single** connection lazily; multiple threads using `executemany`/`commit` on it race on cursor state and can produce `sqlite3.ProgrammingError`. Tests pass because they don't have a real read+write thread collision.

**Fix**: use a connection pool or `threading.local()` so each thread gets its own connection; or guard with `self._lock` (which currently doesn't exist on `SQLiteStore`).

---

### B20. Recall@k denominator change silently flips the metric for "no evidence" questions

**File**: `benchmarks/metrics.py:49-55`

The fix in `12599a3` changed `recall_at_k` from `1.0` (vacuous) to `0.0` when `relevant_ids` is empty. But `harness.evaluate_question` resolves `relevant_ids` as `question.relevant_memory_ids or self.resolve_evidence(question)` — and `resolve_evidence` returns `set()` whenever any `dia_id` from `question.evidence_turns` was lost during ingestion (because of B12 filename collisions, dedup hash collisions, or short-utterance filters in `harness.ingest_session:94`).

So a question whose evidence got dropped during ingest now contributes 0.0 to the mean recall **as if the system failed**, when in reality the harness threw away the gold answer. This is an attribution failure, not a model failure.

**Fix**: emit a third bucket `unmeasurable` for questions with empty relevant_ids; aggregate only over measurable questions.

---

### B21. `MCP server.amf_status` only counts active+decided+archived, not expired

**File**: `src/agent_memory_fabric/mcp_server/server.py:35-46`

```python
return {
    "active": active,
    "decided": decided,
    "archived": archived,
    "total_searchable": active + decided,
}
```

No `expired`, but `total_searchable = active + decided` is fine. The bug is *missing* expired count — observability gap when checking why a memory is missing. Also `total_searchable` excludes archived, but `engine.search(include_archived=True)` does include them, so the field is misleading.

---

## S3 — Minor / cleanup

- **`AMFConfig.scorer_weights` sums to 1.00** but `MultiSignalScorer` only applies 5 of 6 (no `intent`, no `hierarchy` — neither is wired). The sum-to-1 invariant is broken silently. Audit M5 in `analysis/AUDIT_REPORT.md` flagged this for the pre-Sprint-9 weights; still not fixed.
- **`engine.run_transitions` `break` after first matching predicate** — TTL+archive in same tick can't fire together.
- **`StateMachine.evaluate_predicates` is `NotImplementedError`** — dead code.
- **`generate_name` uses `re.sub("[^a-z0-9]", "")`** — strips all non-alnum, so Chinese / accented chars produce empty names that fall back to `"unnamed"`, leading to mass collisions for any non-English vault.
- **`secret_scanner.redact_secrets` re-runs every regex with `seen_rules` not honored** (line 111-113) — same secret matched by multiple rules gets redacted multiple times, replacing already-redacted text.
- **`format_memories_xml` sorts by `TYPE_DISPLAY_ORDER.index` but `groupby` requires sorted-by-key input** — Python's `groupby` only groups consecutive runs. Since the sort key matches the groupby key, this happens to work, but it's fragile to refactor.
- **`AsyncWritePipeline._check_trailing` reassigns `self._thread`** without joining; orphan threads on contended workloads.
- **`MemoryManifest._first_sentence` finds the *minimum* of `0 < idx < 120` for `.`/`!`/`?`/`\n`** but iterates `for sep in (".", "!", "?", "\\n")` — the first match wins, not the earliest character. For `"What? OK."` the `?` (idx=4) wins but only because `.` happens to be checked second; reorder the tuple and behavior changes silently.
- **`ProcedureGC.should_auto_delete` reads `node.recent_outcomes`** (`list[dict]`) but `BetaConfidence.record_outcome` (file `lifecycle/confidence.py`) appends entries whose key may be `"success"` or `"weight"`. Need to verify the schema is consistent.
- **`run_experiment.py:339` prints "MEMORY STATE DISTRIBUTION" header with no body** — empty section.
- **`experiment_log.txt` shows `ModuleNotFoundError`** for plain `python3 -m benchmarks.run_experiment`, while `experiment_output.log` has the full successful run — the project requires `uv run` (or installation in editable mode) and that's not documented anywhere reproducible.
- **`compute_hash` lowercases & strips but does not normalize Unicode (NFC) or collapse internal whitespace** — `"  yes  "` and `"yes"` hash the same, but `"naïve"` and `"naïve"` (NFC vs NFD) hash differently. Audit M20/M21 still open.

---

## Observed Symptom → Root Cause Map

| Observed in `results_20260520_220705.json` | Root cause(s) |
|---|---|
| `precision@5 = 0.0` across all 4 conditions × 5 categories | **B7** (FTS sanitizer empties most queries) + **B3** (recency broken so fallback ranking is noise) |
| `recall@5 = 1.0` everywhere (pre-fix) | Pre-`12599a3` recall returned 1.0 vacuously when `relevant_ids=∅`; **B20** says post-fix this becomes 0.0, equally misleading |
| `staleness_intrusion_rate = 0.0` everywhere | **B5** — `mark_stale` never called from LoCoMo |
| `memory_size = 419` *identical* across all 4 conditions | **B1+B2+B12** — write path is shared (no per-condition divergence in writes) and filename collisions cap node count |
| `qa_accuracy: lifecycle (0.0101) < flat (0.0352)` | **B3+B4** — lifecycle's recency boost is broken AND search mutates state, so lifecycle ranks recently-touched-but-not-relevant nodes higher |
| `semantic_lifecycle` runtime 2632.7s vs 2.7s | **B6** — 199 questions × ~17 turns × 20 LLM calls per turn for irrelevant candidates ≈ tens of thousands of Haiku calls |
| `semantic_lifecycle qa_accuracy = 0.0` (worse than control) | **B6** — random archives of irrelevant nodes occasionally archive the actually-relevant ones |

---

## Recommended Fix Order Before Re-Running Paper 1 Experiment

1. **B7** — fix FTS query sanitizer (preserve more chars, fall back to `MATCH '"phrase"'` for empty result) — *unlocks any ranking signal at all*
2. **B3** — make `compute_decay` actually thread `half_life_days` through Ebbinghaus / power-law (or document that those models ignore it) — *makes condition configs meaningful*
3. **B4** — add `read_only` to `engine.search`; harness uses read-only path during evaluation — *makes results question-order-independent*
4. **B5** — derive `stale_ids` from LoCoMo `category=5` superseded evidence — *makes SIR measurable*
5. **B12** — append id suffix to filenames — *unlocks full corpus size*
6. **B8** — wrap `engine.write` in harness `try/except SecretDetectedError` — *prevents single-token aborts*
7. **B6** — pass embedding+sqlite into `detect_and_archive_contradictions` — *makes semantic_lifecycle actually semantic*
8. **B1+B2** — wire `WriteRouter.execute` properly into `engine.write`, or remove the dead branches — *only critical if Paper 1 wants to claim "REPLACE/EXPIRE" features*
9. **B20** — distinguish "system failed to retrieve" from "harness lost the gold standard" in metrics — *prevents misattribution*

After 1-5 alone, you should see real divergence between conditions; after 6-9, the numbers will be defensible.

---

*End of report.*
