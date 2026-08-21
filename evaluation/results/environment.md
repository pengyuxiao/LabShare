# Evaluation Environment

- Timestamp: 2026-08-18 to 2026-08-19, Asia/Shanghai
- OS: Windows 11 Home China 10.0.26100, 64-bit
- CPU: Intel Core 7 240H, 10 cores / 16 logical processors
- RAM: 16,454,352 KiB visible (~15.7 GiB)
- Java: Oracle JDK 25 LTS; Maven compiler release 17
- Spring Boot: 3.3.4
- Maven: 3.9.9
- Docker Engine / Compose: 29.7.2 / 5.4.0
- MySQL / Redis / RabbitMQ / PostgreSQL-PGVector images: `mysql:8.4`, `redis:7.4-alpine`, `rabbitmq:4-management`, `pgvector/pgvector:pg16`
- GPU: unavailable to local evaluator (`nvidia-smi` unavailable)
- Chat / embedding: `qwen-plus` / `text-embedding-v4` (1024 dimensions)
- Dataset sizes: requirement 100, recommendation 100, RAG 60

Secrets were loaded from ignored `.env`; no API key value is stored in evaluation artifacts.
