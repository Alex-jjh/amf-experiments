# AMF Experiment: Parameter → Metric Impact Map

## 指标定义

| 指标 | 含义 | 理想值 |
|------|------|--------|
| **QA Accuracy** | 检索到的记忆中包含正确答案的比例 | 越高越好 |
| **Precision@5** | 检索到的 top-5 中有多少是问题的 evidence | 越高越好 |
| **Recall@5** | 问题的 evidence 中有多少出现在 top-5 | 越高越好 |
| **SIR** | Staleness Intrusion Rate — 检索结果中过时记忆的比例 | 越低越好（0 = 完美） |
| **Memory Size** | 可检索的记忆总数 | 适中（太多=噪声，太少=信息丢失） |

---

## 影响因素全景图

### A. 归档策略参数（控制 SIR vs QA 的 tradeoff）

| 参数 | 当前值 | 影响的指标 | 机制 | 调大→ | 调小→ |
|------|--------|-----------|------|-------|-------|
| `half_life_days` | 30 | SIR, QA, Memory Size | 控制 decay 下降速度 | 衰减慢→更少归档→QA↑ SIR↑ | 衰减快→更多归档→QA↓ SIR↓ |
| `forget_threshold` | 0.05 | SIR, Memory Size | decay 跌到此值以下才归档 | 门槛高→更多归档→SIR↓ QA↓ | 门槛低→更少归档→SIR↑ QA↑ |
| `min_inactive_days` | 30 | SIR, Memory Size | 多久不访问才有资格归档 | 保护期长→更少归档→QA↑ SIR↑ | 保护期短→更多归档→QA↓ SIR↓ |
| `promote_threshold` | 0.65 | QA, Memory Size | composite_score 超过此值→DECIDED（免归档） | 难 promote→更多被归档 | 易 promote→更多被保护 |

**核心 tradeoff:** 归档越激进 → SIR 越低（好）但 QA 也越低（坏）。Sweet spot = SIR≈0 且 QA≥Flat。

---

### B. 检索排序参数（控制 Precision/Recall/QA）

| 参数 | 当前值 | 影响的指标 | 机制 | 调大→ | 调小→ |
|------|--------|-----------|------|-------|-------|
| `weights.bm25` | 0.25 | Precision, QA | 关键词匹配权重 | 精确匹配权重大→Precision↑ | 语义信号更重要 |
| `weights.semantic` | 0.20 | Recall, QA | 向量相似度权重（需要 embedding） | 语义召回↑ | 关键词主导 |
| `weights.recency` | 0.25 | QA, SIR | 新记忆排名更高 | 偏向新→temporal QA↑ 但旧事实↓ | 时间不敏感 |
| `weights.frequency` | 0.15 | QA | 高频访问记忆排名更高 | 热门优先 | 冷门也有机会 |
| `weights.graph_proximity` | 0.15 | Precision | 图关系（wikilink）加权 | 关联记忆更高 | 独立评分 |
| `top_k` | 5 | Precision, Recall | 返回多少条结果 | Recall↑ Precision↓ | Precision↑ Recall↓ |

---

### C. 模型选择（控制 Semantic 条件效果）

| 因素 | 当前 | 影响的指标 | 机制 |
|------|------|-----------|------|
| **矛盾检测模型** | Haiku 4.5 | SIR (semantic), Memory Size | 判断新旧记忆是否矛盾→归档旧的 |
| **Reranker 模型** | Haiku 4.5 | Precision, QA | 二次精排 top-20 → top-5 |

| 模型 | 速度 | 矛盾检测准确率 | 成本 |
|------|------|---------------|------|
| Claude 3 Haiku | 最快 | 低（误杀多） | $ |
| Claude 4.5 Haiku | 快 | 中（当前：太保守） | $$ |
| Claude Sonnet 4 | 中 | 高 | $$$ |
| Claude Sonnet 4.5/4.6 | 较慢 | 最高 | $$$$ |

---

### D. 实验设计参数（控制实验环境）

| 参数 | 当前值 | 影响 | 说明 |
|------|--------|------|------|
| `time_gap_hours` | 72 | 决定时间跨度 | 5 sessions × 72h = 15 天；19 sessions × 72h = 57 天 |
| `max_entries` | 1 | 数据量 | 1 entry = 19 sessions, 199 questions；10 entries = ~2000 questions |
| `turn_size` (chunking) | 12 | 写入粒度 | 每次提取多少轮对话 |

**时间跨度 vs 参数的关系：**
```
实际跨度 = (num_sessions - 1) × time_gap_hours / 24

归档条件 = inactive_days > min_inactive_days AND decay < forget_threshold
decay at time T = 0.5^(T / half_life_days)

例：half_life=30, 在第 57 天：decay = 0.5^(57/30) = 0.27 > 0.05 → 不归档
    half_life=21, 在第 57 天：decay = 0.5^(57/21) = 0.14 > 0.05 → 不归档
    half_life=14, 在第 57 天：decay = 0.5^(57/14) = 0.06 ≈ 0.05 → 边界归档
```

---

### E. 数据特征（不可控但影响结果）

| 因素 | LoCoMo 特征 | 影响 |
|------|-------------|------|
| 对话长度 | 平均 15 turns/session | 每 session 产出 ~22 个 memory nodes |
| 事实更新频率 | category 5 占 24% (47/199) | SIR 的可测量空间 |
| 答案长度 | 1-5 words 居多 | token_recall 匹配难度 |
| 多跳问题比例 | category 4 占 35% (70/199) | 需要多条记忆才能回答 |

---

## 两次实验对照

| | Run 1 (激进) | Run 2 (保守) | 理想 Sweet Spot |
|---|---|---|---|
| half_life | 14d | 30d | **21d** |
| threshold | 0.1 | 0.05 | **0.05** |
| min_inactive | 14d | 30d | **21d** |
| 模型 | Haiku 3 | Haiku 4.5 | **Sonnet 4** |
| Memory Size | 343 (归档76) | 419 (归档0) | ~380 (归档~40) |
| SIR | 0.0 ✅ | 0.014 ⚠️ | ≈0 |
| QA | 0.116 ❌ | 0.161 ⚠️ | ≥0.196 (≥Flat) |

---

## 推荐下次实验参数

```
# Sweet spot 候选（需验证）
half_life_days = 21
forget_threshold = 0.05
min_inactive_days = 21
model = claude-sonnet-4-20250514-v1:0  # 更准确的矛盾检测
```

预期：57 天前的记忆 decay = 0.5^(57/21) = 0.14 > 0.05 → 不归档
      36 天前 decay = 0.5^(36/21) = 0.30 > 0.05 → 不归档
      只有 access_count=0 + 最旧的几个 session 记忆在长时间衰减后才会被归档

**真正的 unlock：** 让 PromotionPredicate 把高频访问的旧记忆 promote 到 DECIDED（免于归档），这样归档只清理真正无人问津的噪声记忆。
