package com.labshare.evaluation;
import com.labshare.common.Result; import com.labshare.dto.*; import com.labshare.rag.*; import com.labshare.ai.RealAiModelService; import com.labshare.recommendation.ResourceRecommendationService; import java.util.*; import lombok.RequiredArgsConstructor; import org.springframework.context.annotation.Profile; import org.springframework.security.core.Authentication; import org.springframework.web.bind.annotation.*;
@RestController @Profile("evaluation") @RequestMapping("/api/evaluation") @RequiredArgsConstructor public class EvaluationController {
 private final ResourceRecommendationService recommendations; private final KnowledgeRetrievalService retrieval; private final RealAiModelService real;
 @PostMapping("/recommend") Result<?> recommend(Authentication a,@RequestBody RecommendationRequest q){return Result.ok(recommendations.recommend((Long)a.getPrincipal(),q));}
 @PostMapping("/rag/retrieve") Result<?> retrieve(@RequestBody RagChatRequest q){return Result.ok(retrieval.retrieve(q.question(),q.resourceId(),q.topK()==null?5:q.topK()));}
 @PostMapping("/rag/answer") Result<?> answer(@RequestBody EvaluationAnswerRequest q){return Result.ok(real.chat(q.question(),q.context()));}
 public record EvaluationAnswerRequest(String question,List<RetrievedChunk> context) {}
}
