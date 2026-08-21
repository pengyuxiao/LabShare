# Evaluation Environment

- Evaluation date: 2026-08-18 to 2026-08-19 (Asia/Shanghai)
- OS: Windows 11 Home China, 10.0.26100, 64-bit
- CPU: Intel Core 7 240H, 10 cores / 16 logical processors
- Memory: 16,454,352 KiB visible (~15.7 GiB)
- GPU: Not available to the local evaluator (`nvidia-smi` unavailable)
- Java runtime used: Oracle JDK 25 LTS; project compilation target: Java 17
- Maven: 3.9.9
- Docker Engine: 29.7.2
- Docker Compose: 5.4.0
- MySQL: `mysql:8.4` (`sha256:b3b90af2a655...`)
- Redis: `redis:7.4-alpine` (`sha256:e7723ff73d96...`)
- RabbitMQ: `rabbitmq:4-management` (`sha256:eb5295d08332...`)
- PostgreSQL/PGVector: `pgvector/pgvector:pg16` (`sha256:ccc6e83d6e35...`)
- AI provider protocol: OpenAI-compatible DashScope endpoint
- Chat model: `qwen-plus`
- Embedding model: `text-embedding-v4`, 1024 dimensions
- Application endpoint: local Spring Boot process on port 18081

Secrets were loaded from the ignored project `.env`; no key value was written to evaluation artifacts or logs.
