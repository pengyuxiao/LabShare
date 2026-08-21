package com.labshare.evaluation.mq;
import java.util.concurrent.atomic.AtomicBoolean; import org.springframework.context.annotation.Profile; import org.springframework.stereotype.Component;
@Component @Profile("evaluation") public class EvalOutboxFaultInjector {private final AtomicBoolean armed=new AtomicBoolean(false);public void arm(){armed.set(true);}public boolean consume(String type){return "EVALUATION_OUTBOX_RETRY".equals(type)&&armed.compareAndSet(true,false);}}
