# Run V3 Baseline

1. Requirement: `powershell -ExecutionPolicy Bypass -File .\evaluation\run_v3_baseline.ps1 -Module requirement`
2. Recommendation: `... -Module recommendation`
3. RAG Retrieval: `... -Module rag-retrieval`
4. RAG Answer: `... -Module rag-answer`
5. Redis: `... -Module redis`
6. Reservation: `... -Module reservation`
7. RabbitMQ: `... -Module rabbitmq`
8. Tests: `... -Module tests`

Use `-SmokeLimit 1` for a one-case smoke run. Requirement and RAG raw results are JSONL and resume automatically by ID.
