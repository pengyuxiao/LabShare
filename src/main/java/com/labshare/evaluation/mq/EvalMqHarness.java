package com.labshare.evaluation.mq;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.labshare.config.RabbitMqConfig;
import com.labshare.entity.MqConsumeRecord;
import com.labshare.entity.OutboxEvent;
import com.labshare.mapper.MqConsumeRecordMapper;
import com.labshare.mapper.OutboxEventMapper;
import com.labshare.mq.DomainEvent;
import java.time.Instant;
import java.time.LocalDateTime;
import java.util.Map;
import java.util.UUID;
import lombok.RequiredArgsConstructor;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Service;
import com.labshare.mq.OutboxWorker;

/** Evaluation-profile trigger/query layer that reuses the production exchange, idempotency table and outbox schema. */
@Service @Profile("evaluation") @RequiredArgsConstructor
public class EvalMqHarness {
 private final RabbitTemplate rabbit; private final MqConsumeRecordMapper records; private final OutboxEventMapper outbox; private final EvalMqConsumer consumer; private final OutboxWorker worker; private final EvalOutboxFaultInjector fault;
 public String publishDuplicate(int count){String id="evaluation-duplicate-"+UUID.randomUUID();for(int i=0;i<count;i++)send(id,"EVALUATION_DUPLICATE","{}");return id;}
 public String publishRetry(int failTimes){String id="evaluation-retry-"+UUID.randomUUID();send(id,"EVALUATION_RETRY","{\"failTimes\":"+failTimes+"}");return id;}
 public String publishDlq(){String id="evaluation-dlq-"+UUID.randomUUID();send(id,"EVALUATION_DLQ","{\"alwaysFail\":true}");return id;}
 public long businessExecutions(String id){return records.selectCount(new LambdaQueryWrapper<MqConsumeRecord>().eq(MqConsumeRecord::getEventId,id));}
 public int attempts(String id){return consumer.attempts(id);}
 public long createOutbox(boolean retry){var e=new OutboxEvent();e.setEventId("evaluation-outbox-"+UUID.randomUUID());e.setEventType(retry?"EVALUATION_OUTBOX_RETRY":"EVALUATION_OUTBOX");e.setAggregateId(0L);e.setPayload("{\"evaluation\":true}");e.setStatus("NEW");e.setRetryCount(0);e.setNextRetryTime(LocalDateTime.now());outbox.insert(e);return e.getId();}
 public OutboxEvent outbox(long id){return outbox.selectById(id);}
 public Map<String,Object> verifyOutboxRetry(){long id=createOutbox(true);fault.arm();worker.publish();var first=outbox(id);boolean retry="RETRY".equals(first.getStatus())&&first.getRetryCount()>=1;first.setNextRetryTime(LocalDateTime.now());outbox.updateById(first);worker.publish();return Map.of("retryObserved",retry,"finalStatus",outbox(id).getStatus());}
 private void send(String id,String type,String payload){rabbit.convertAndSend(RabbitMqConfig.EXCHANGE,type,new DomainEvent(id,type,0L,Instant.now(),payload));}
}
