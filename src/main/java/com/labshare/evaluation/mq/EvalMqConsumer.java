package com.labshare.evaluation.mq;
import com.labshare.config.RabbitMqConfig;
import com.labshare.mq.DomainEvent;
import com.labshare.service.MqIdempotencyService;
import com.rabbitmq.client.Channel;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;
import lombok.RequiredArgsConstructor;
import org.springframework.amqp.core.Message;
import org.springframework.amqp.rabbit.annotation.RabbitListener;
import org.springframework.context.annotation.Profile;
import org.springframework.stereotype.Component;
@Component @Profile("evaluation") @RequiredArgsConstructor public class EvalMqConsumer {
 private final MqIdempotencyService idempotency; private final ConcurrentHashMap<String,AtomicInteger> attempts=new ConcurrentHashMap<>();
 @RabbitListener(queues=RabbitMqConfig.QUEUE,ackMode="MANUAL") public void consume(DomainEvent e,Message m,Channel c)throws Exception {
  if(!e.eventType().startsWith("EVALUATION_")){c.basicNack(m.getMessageProperties().getDeliveryTag(),false,true);return;}
  int n=attempts.computeIfAbsent(e.eventId(),k->new AtomicInteger()).incrementAndGet();
  if(e.payload().contains("alwaysFail") || e.payload().contains("failTimes")&&n==1)throw new IllegalStateException("evaluation fault injection");
  idempotency.consume(e.eventId(),e.eventType(),"evaluation-harness",()->{});c.basicAck(m.getMessageProperties().getDeliveryTag(),false);
 }
 public int attempts(String id){var a=attempts.get(id);return a==null?0:a.get();}
}
