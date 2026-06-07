# Watchlist — ICML 2026 papers not yet on arXiv (2026-06-07)

These 3 papers (from the ICML-2026 Agent-Memory vol.2 list) are **accepted but not yet on arXiv** — only ICML virtual poster pages exist. No PDF to download yet. Re-check arXiv periodically; abstracts captured below from the poster pages.

---

## MemDecoder: Enhancing Test-Time Compute for LLM Agents via Reinforced Memory Decoding
- **Poster:** https://icml.cc/virtual/2026/poster/65523
- **arXiv:** not yet
- **Gist:** Frames agentic memory *composition* as autoregressive **index decoding** over a retrieved candidate set, using a lightweight Transformer encoder–decoder to emit an ordered sequence of memory elements — task-aware few-shot reasoning *without* generating textual demonstrations. Trained via SFT + RLVR; introduces a **ranking-aware GRPO** variant exploiting pairwise comparisons within response groups. Beats heuristic-retrieval + LLM-rerank on VQA, math, science QA.
- **AMF relevance:** directly targets P3's model-native **read/selection** layer (the "which memories + what order" decision moved into a trained decoder). Closest learned competitor to AMF's proactive-retrieval gateway; cite in P3.

## Textual Stochastic Gradient Descent (TSGD): Discrete Optimization of External Memory for Reasoning Language Agents
- **Poster:** https://icml.cc/virtual/2026/poster/60510
- **arXiv:** not yet
- **Gist:** Treats the experience library as a **learnable parameter under an explicit capacity budget** (Experience Risk Minimization). **TSGD** = discrete optimization via failure-driven **Add/Edit/Delete**, estimating "textual gradients" through self-reflection + dual-verification (anti-overfitting). Cures **append-only "memory saturation."** On MATH/AIME: up to +18.7% over zero-shot, beats static RAG, compresses hundreds of experiences into ~30 high-utility rules.
- **AMF relevance:** the sharpest hit on the seminar **"write-discipline / invalidation" tax** and on Mem0-v3 ADD-only saturation. Its Add/Edit/Delete-under-budget is a learned analogue of AMF's lifecycle trim/archive. Cite in P2 (write/decision) and the simplicity-debate section.

## MemIncept: Steering LLM Agents via Cooperative Stealthy Memory Injections
- **Poster:** https://icml.cc/virtual/2026/poster/66667
- **Authors:** Nan Yan, Qian Lou, Jiarong Xing
- **arXiv:** not yet
- **Gist:** Black-box **memory-poisoning attack** using only benign-looking queries. Instead of one malicious record, generates a **cooperative query set** via a bidirectional ("meet-in-the-middle") evolutionary strategy — forward pass drives the target outcome, backward pass keeps queries semantically close to benign ones for reliable retrieval. Near-undetectable to humans + filters, success comparable to explicit attacks.
- **AMF relevance:** the **security/normative (T8) + transparency** angle — long-term memory as an attack surface. Motivates AMF's provenance + recoverable-state + human-auditable-Markdown story as a *defense* (poisoned records are inspectable/revertible). Cite in the transparency/governance discussion.

---
*Related already-downloaded prior art on memory attacks: MINJA (2503.03704, query-only injection), DrunkAgent (2503.23804), MEMFLOW / From Storage to Steering (2603.15125). Search these if building the security angle.*
