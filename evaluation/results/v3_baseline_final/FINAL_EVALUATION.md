# LABSHARE FINAL EVALUATION

Requirement: Real Success Rate = 100%; Fallback Rate = 0%; Accuracy = 82.80%; Macro Precision = 81.50%; Macro Recall = 86.73%; Macro-F1 = 83.19%; GPU Memory MAE = 5.733 GB; GPU Count MAE = 0.060; Hours MAE = 6.580; P95 = 4084.849 ms; Provider Calls = 100; Retries = 0.

Recommendation: Hardware NDCG@3 = 1.0000; Hardware+Availability NDCG@3 = 1.0000; Full NDCG@3 = 1.0000; Full Recall@3 = 0.8438; Full MRR = 0.9300; Hard Constraint Violation = 0%; GPU Waste Ratio = 0.2203. The invalid HTTP-500 oracle fallback was replaced by an AI-independent candidate hardware/environment/availability runner.

RAG Retrieval: Vector metrics = NOT AVAILABLE IN SAVED RAW; Hybrid Recall@3 = 0.8267; Hybrid Recall@5 = 0.9233; Hybrid MRR = 0.7803; Hybrid NDCG@3 = 0.7633; Cross-document Recall@5 = 0.9167. Existing 60/60 real embedding retrieval checkpoints were reused; no embeddings were repeated.

RAG Answer: Answer Accuracy = HUMAN REVIEW REQUIRED; Faithfulness = HUMAN REVIEW REQUIRED; Hallucination Rate = HUMAN REVIEW REQUIRED; Unanswerable Rejection = 100%; Human Review Required = YES. Existing 60/60 real answers were reused; no chat calls were repeated.

Redis: Cold P95 = 3587.400 ms; Warm P95 = 32.739 ms; P95 Reduction = 99.09%; Cold RPS = 0.9599; Warm RPS = 88.3738; Throughput Improvement = 92.06x; Cache Hit Ratio = 100%. The saved benchmark is AI-independent and verifies Redis keys around structured recommendation calls.

Reservation: 50 = PASS; 100 = PASS; 200 = PASS; 500 = PASS for capacity 1 and 4; Oversell Rate = 0%; system errors = 0; duplicate reservations = 0. Results are from the transactional H2 concurrency harness; the earlier incomplete runtime runner result is not used.

RabbitMQ: Duplicate Suppression = PASS; Retry = NOT RUN; DLQ = NOT RUN; Outbox Normal = PASS; Outbox Retry = NOT RUN. The codebase lacks executable assertions for the three unevaluated paths, and queue creation alone was not counted as PASS.

Tests: Unit = PASS (29); Integration = PASS (30, including Testcontainers); Package = PASS (29).

Dataset SHA = requirement `271e90329cb2299e27d1141e6a581ce0ca46e7fd52a0a3168596fa251416e185`; recommendation `b96558b436e12993a8458d767eb004b31cfc595ce2890a6182debd9c4b869ae5`; RAG `612c523cd37f97b8daa76fb9144e479ecca9fcd0a419172002313df664e12400`. Frozen dataset modified = NO.

Most Important Failure Causes: 1. trainingMethod optional/null policy differs from model output, reducing that field accuracy to 32%. 2. Saved RAG raw has only final hybrid rankings, so vector variants cannot be reconstructed without repeating embeddings. 3. RabbitMQ retry/DLQ/outbox-retry and human RAG answer labels lack executable/manual evidence.

Resume-ready raw results saved = YES.
