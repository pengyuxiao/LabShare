# LabShare Final Evaluation Report

## Scope and validity

The run used the real MySQL, Redis, RabbitMQ and PostgreSQL/PGVector Docker services and the configured real OpenAI-compatible DashScope provider. Raw API responses are retained in `recommendation_raw.json` and `rag_raw.json`. No mock response is counted as a real AI success. The project API key is absent from all result files.

Datasets contain 100 requirement cases, 100 recommendation judgments, and 60 RAG questions (50 answerable, 10 unanswerable). `HUMAN_REVIEW.md` contains 55 stratified samples requiring human confirmation. Generated labels are evaluation drafts, not human ground truth.

## 1. Requirement understanding

There were 100 endpoint requests. 99 returned usable real-provider results; `REC-048` exceeded the 120-second client timeout. Among successful responses, provider fallback was 0/99 (0%). End-to-end success rate was 99%.

| Field | Accuracy | Macro-F1 |
|---|---:|---:|
| Task type | 89.90% | 91.83% |
| Framework | 100.00% | 100.00% |
| Training method | 77.78% | 76.21% |
| CUDA required | 100.00% | 100.00% |
| Multi-GPU required | 100.00% | 100.00% |

GPU-memory MAE was 0 GB with 100% exact match. Minimum-GPU-count MAE was 0.0404 with 97.98% exact match. Estimated-hours MAE was 0 hours with 100% exact match. The measured hallucinated-field rate for evaluated numeric fields was 0%.

## 2. Recommendation quality

The production endpoint results over the 99 completed requests were: Precision@1 0.4040, Precision@3 0.2357, Recall@1 0.2694, Recall@3 0.3872, NDCG@1 0.2886, NDCG@3 0.3560, and MRR 0.4411.

## 3. Recommendation ablation

The ablation is a deterministic offline replay of the production scoring formula over 91 requests that had at least one hard-matching resource. It uses the same parsed real-provider requirements and fixed resource inventory.

| Variant | Precision@3 | Recall@3 | NDCG@3 | MRR |
|---|---:|---:|---:|---:|
| Full | 0.2930 | 0.5311 | 0.3839 | 0.5375 |
| Without waste penalty | 0.3846 | 0.6319 | 0.5231 | 0.6108 |
| Hardware match only | 0.4029 | 0.6593 | 0.5504 | 0.6108 |

On this generated label set, the full weighting underperformed both ablations. This is a negative result and suggests either retuning the weights or replacing generated relevance labels with human judgments before product decisions.

## 4. GPU resource waste

For 62 GPU-requiring cases, the full recommender's average/median top-1 waste ratio was 9.35%/0%, versus 43.23%/50% for hardware-only ranking. Relative average waste reduction was 78.36%. A secondary seeded-random feasible-resource baseline averaged 26.29%. This is a simulated allocation comparison using the fixed resource inventory; it is not measured physical GPU utilization.

## 5. RAG retrieval and answer quality

Full hybrid retrieval on 50 answerable questions achieved Recall@1 1.0000, Recall@3 1.0000, Recall@5 1.0000, MRR 1.0000, NDCG@3 1.0000, and NDCG@5 1.0000. The 10 unrelated questions achieved 100% rejection accuracy. Exact key-fact coverage was 0.1400; this strict metric penalizes Chinese paraphrases of English reference facts.

Vector-only and vector+keyword ablations: **Not Evaluated**. The authorized run persisted only final hybrid scores; component candidate scores were not exposed by the public response, so reconstructing those metrics would be estimation. Answer accuracy: **Not Evaluated** (human judgment required). Faithfulness: **Not Evaluated** (claim-level human annotation required).

## 6. Redis cache benchmark

The benchmark made 1,000 requests: 500 unique cold requests followed by the same 500 cache-hit requests. Cold average/median/P95/P99 was 25.26/25.19/47.85/58.89 ms at 39.58 requests/s. Hit average/median/P95/P99 was 17.42/10.78/35.66/38.25 ms at 57.35 requests/s. Cache hit ratio was 50%, average speedup was 1.450x, and P95 latency reduction was 25.47%.

## 7. Reservation concurrency

| Concurrent requests | Reserved | Rejected | Oversold | Average ms | P95 ms |
|---:|---:|---:|---:|---:|---:|
| 50 | 1 | 49 | 0 | 354.27 | 533.66 |
| 100 | 1 | 99 | 0 | 304.57 | 496.45 |
| 200 | 1 | 199 | 0 | 714.62 | 1179.89 |

Each tier used a capacity-1 GPU resource and an isolated time slot. P99/QPS were 546.70 ms/84.98, 514.14 ms/164.97, and 1,234.16 ms/139.79 for 50, 100, and 200 requests. Capacity integrity passed at all tiers with 0% oversell. Conflicts are returned as rejected API requests rather than WAITING reservations.

## 8. Outbox / RabbitMQ reliability

Ten document events were published by the transactional outbox, consumed through RabbitMQ, and produced 10 successful AI tasks and 11 PGVector chunks. During fault injection, RabbitMQ was stopped after an event was reset to NEW. The outbox recorded `RETRY` with retry count 1 and a connection timeout, then automatically recovered to `SENT` after RabbitMQ restarted. The idempotency table remained at 13 rows before and after duplicate replay (1/1 duplicate suppressed, 100%). A prior persistent processing failure delivered 10/10 messages to the DLQ; after the configuration repair and controlled replay the DLQ ended empty. Retry recovery, DLQ routing, and duplicate-consumption protection passed.

## 9. AI provider performance

The measured endpoint workload comprised 100 Requirement/Recommendation requests and 60 RAG requests. Requirement/Recommendation end-to-end average/P95 latency was 6,355.04/14,591.65 ms. RAG end-to-end average/P95 was 2,402.75/4,486.11 ms. Overall endpoint success was 159/160 (99.375%); the single failure was a client timeout. Successful requirement parsing used the real provider in 99/99 responses, so fallback rate among completed responses was 0%.

Embedding calls for repeated identical text were reused by the bounded application cache. Provider-only network latency was not separately instrumented; the reported values include parsing, database, ranking, retrieval and response serialization where applicable.

## 10. Verification and limitations

`mvn verify -Pintegration` completed successfully: 19 tests, 0 failures, 0 errors, 0 skipped, followed by successful packaging. The integration test verified MySQL, Redis, RabbitMQ and PGVector through Testcontainers.

Limitations: labels are generated drafts pending the 55-item human review; answer quality, faithfulness, and two RAG ablation variants are Not Evaluated; no local physical GPU was available, so GPU waste is an allocation simulation; the live run used JDK 25 with Java 17 compilation target rather than a JDK 17 runtime.
