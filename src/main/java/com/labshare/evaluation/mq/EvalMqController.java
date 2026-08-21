package com.labshare.evaluation.mq;
import com.labshare.common.Result;
import java.util.Map;
import lombok.RequiredArgsConstructor;
import org.springframework.context.annotation.Profile;
import org.springframework.web.bind.annotation.*;
@RestController @Profile("evaluation") @RequestMapping("/api/evaluation/mq") @RequiredArgsConstructor
public class EvalMqController {
 private final EvalMqHarness harness;
 @PostMapping("/duplicate") Result<Map<String,Object>> duplicate(@RequestParam(defaultValue="100")int count){var id=harness.publishDuplicate(count);return Result.ok(Map.of("eventId",id,"deliveries",count));}
 @PostMapping("/retry") Result<Map<String,Object>> retry(@RequestParam(defaultValue="1")int failTimes){var id=harness.publishRetry(failTimes);return Result.ok(Map.of("eventId",id));}
 @PostMapping("/dlq") Result<Map<String,Object>> dlq(){return Result.ok(Map.of("eventId",harness.publishDlq()));}
 @PostMapping("/outbox") Result<Map<String,Object>> outbox(@RequestParam(defaultValue="false")boolean retry){return Result.ok(Map.of("outboxId",harness.createOutbox(retry)));}
 @PostMapping("/outbox/retry") Result<Map<String,Object>> outboxRetry(){return Result.ok(harness.verifyOutboxRetry());}
 @GetMapping("/duplicate/{id}") Result<Map<String,Object>> duplicateStatus(@PathVariable String id){return Result.ok(Map.of("businessExecutions",harness.businessExecutions(id),"attempts",harness.attempts(id)));}
}
