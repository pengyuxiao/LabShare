package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*; import java.time.LocalDateTime;
@Data @EqualsAndHashCode(callSuper=true) @TableName("mq_consume_record") public class MqConsumeRecord extends BaseEntity { private String eventId; private String eventType; private String consumerName; private String status; private LocalDateTime consumedAt; }
