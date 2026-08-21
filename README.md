# LabShare

LabShare 是面向高校计算机科研场景的 AI 驱动计算资源匹配与动态调度平台，管理 GPU、高性能服务器、存储和软件环境。

## 启动

快速开发模式不要求 Redis 或 RabbitMQ：

```powershell
mvn spring-boot:run -Dspring-boot.run.profiles=dev-lite
```

真实中间件模式：

```powershell
Copy-Item .env.example .env
docker compose up -d
mvn spring-boot:run -Dspring-boot.run.profiles=dev
```

接口文档为 `http://localhost:8080/doc.html`，健康检查和指标分别为 `/actuator/health`、`/actuator/metrics`。开发账号为 `admin/admin123`、`researcher/user123`。密码和密钥均可用环境变量覆盖，代码中不保存生产凭据。

## Architecture

Controller 只做协议转换和校验，Service 负责领域规则，MyBatis-Plus Mapper 负责持久化。MySQL 是最终事实来源；Redis 用于缓存、候补排序和多实例锁；RabbitMQ 只承载事务提交后的异步工作；Outbox 连接本地事务与消息发布。

## Reservation Concurrency Control

预约流程为：参数校验 → `resourceId` Redisson 锁 → MySQL 资源行 `FOR UPDATE` → 区间重叠、重复和容量检查 → Reservation 与 Outbox 同事务提交。

- 不使用单纯数据库锁，是为了在请求到达数据库前降低热点行竞争。
- 不使用全局 Redisson 锁，因为不同资源应当并行预约。
- 使用资源级锁而非起始小时锁，是因为 `10:00–12:00` 与 `11:00–13:00` 必须进入同一临界区。
- 数据库行锁和唯一约束仍是最终兜底，因为 Redis 可能失效、分区或发生锁租约异常。
- `CANCELLED`、`FINISHED`、`EXPIRED` 不计入占用；边界相接的区间允许并存。

## Recommendation Pipeline

候选召回 → 硬约束过滤 → 环境、可用性、等待、历史偏好和利用率软评分 → 资源浪费惩罚 → PriorityQueue Top-K。返回每个评分分项与中文原因，历史画像会影响 preference 分数。

## Waiting Queue

候补持久化到 MySQL，并同步至 `labshare:waiting:{resourceId}` Redis ZSet。评分为：

```text
0.35 waitingTime + 0.30 requirementMatch + 0.20 fairness + 0.15 utilization
```

分项均归一化到 `[0,1]`。释放事件触发重新评分并生成十分钟 `OFFERED`；超时后标记 `EXPIRED` 并调度下一候选人。ZSet 适合动态分数排序和 Top 候选读取，数据库保留恢复依据。

## Redis Cache Strategy

推荐缓存命名空间为 `labshare:recommend:{userId}:{profileVersion}`，请求特征作为 Hash field。命中直接返回，未命中计算并写入 TTL。画像变化只递增 `profileVersion`，旧缓存自然过期，避免大规模主动删除。预热任务只处理最近七天活跃用户，并用 Redisson 全局任务锁保证多实例唯一执行。

## RabbitMQ Event Flow

事件统一包含 `eventId/eventType/aggregateId/occurredAt/payload`。RabbitMQ 使用持久 Topic Exchange、manual ack、重试配置和 DLQ。消费者用 `mq_consume_record(event_id, consumer_name)` 唯一约束实现幂等，避免重复候补调度或画像更新。

## Transactional Outbox

预约状态与 `outbox_event` 在同一个 MySQL 本地事务内写入。Worker 扫描 `NEW/RETRY`，使用 publisher confirm 和 correlation id 发布；成功转为 `SENT`，失败指数延后重试。这样避免数据库事务已提交但 MQ 事件丢失。

## Failure Degradation

`dev-lite` 使用 H2、Mock AI 和本地 JVM 锁；Redis 缓存或 ZSet 不可用时回退数据库计算，RabbitMQ 不参与核心提交。`dev` 则启用 MySQL、Redis/Redisson、RabbitMQ 与 Outbox Worker。PGVector 结构已保留，完整 RAG 属于第三阶段。

## 验证与压测

```powershell
mvn clean test
python scripts/reservation-concurrency-test.py --resource-id 1 --capacity 1
python scripts/recommendation-cache-test.py
```

脚本输出真实请求数、成功/候补/失败数、平均与 P95 延迟、超卖数，或缓存冷热延迟和加速比；不会写入预设性能数字。

## AI Architecture

```text
User Requirement
      ↓
AiModelService (real or mock)
      ↓
ResearchRequirement DTO
      ↓
RequirementValidator
      ↓
Recommendation Engine
      ↓
Top-K Resources + readiness + reasons

Document → AiTask + Outbox → RabbitMQ → Chunk → Embedding → PGVector
Question → Hybrid Retrieval → Rule Rerank → Context → LLM → Answer + Sources
```

### Requirement Understanding

`ResearchRequirement` uses enums, integers, booleans and `BigDecimal` confidence. Real provider output is validated for legal task/framework values, GPU memory up to 640 GB, GPU counts up to 32, duration up to 720 hours, and confidence in `[0,1]`. Invalid output or missing `AI_API_KEY` falls back to the deterministic parser rather than failing the endpoint.

### Resource Matching

Structured requirements feed the deterministic recommender. Its score details expose hardware match, environment readiness, availability, waiting time, user preference, utilization, and waste penalty. `/api/ai/recommend` also retrieves resource-specific guide sections for each Top-3 result.

### RAG Pipeline and Hybrid Retrieval

TXT/Markdown/PDF uploads create `resource_document`, `AiTask`, and an Outbox event immediately. Markdown headings and paragraph boundaries are preserved before size limiting and overlap. Vector similarity is combined with exact technical-keyword and resource relevance scores; candidates are reranked using the configured weights.

### Hallucination Control

The assistant answers only from retrieved context. Scores below `labshare.rag.min-relevance-score` return an explicit insufficient-information response. Prompts forbid invented commands, hosts, accounts and paths. LabShare is advisory only and never executes SSH, sudo, Docker, rm, chmod, or kill commands.

### AI Fallback Strategy

`dev-lite` uses deterministic 64-dimensional embeddings and Mock AI. `dev` can use an OpenAI-compatible provider through environment variables. Missing or invalid external configuration never prevents startup and activates fallback.

### PGVector Schema

`resource_document_chunk` stores document/resource IDs, filename, section, chunk index, content, JSON metadata, and a configurable vector. The dev PGVector schema defaults to 1536 dimensions; dev-lite stores mock vectors as JSON in H2 and executes the same cosine/hybrid/rerank logic.

### AI Async Task

Document tasks transition `WAITING → RUNNING → SUCCESS/FAILED`, record retry count and error message, and update document status/chunk count. Dev uses RabbitMQ; dev-lite uses a scheduler so the full path remains testable without middleware.

Infrastructure tests are isolated behind:

```powershell
mvn verify -Pintegration
```

Testcontainers automatically skips the integration class when Docker is unavailable.
