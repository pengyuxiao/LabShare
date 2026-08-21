package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*; import java.time.LocalDateTime;
@Data @EqualsAndHashCode(callSuper=true) @TableName("outbox_event") public class OutboxEvent extends BaseEntity { private String eventId; private String eventType; private Long aggregateId; private String payload; private String status; private Integer retryCount; private LocalDateTime nextRetryTime; private LocalDateTime sentAt; private String lastError; private String lockedBy; private LocalDateTime lockedAt; }
