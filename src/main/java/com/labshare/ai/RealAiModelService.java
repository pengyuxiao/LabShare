package com.labshare.ai;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.labshare.rag.RetrievedChunk;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientResponseException;

import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.node.ObjectNode;

@Service
@ConditionalOnProperty(name = "labshare.ai.mode", havingValue = "real")
public class RealAiModelService implements AiModelService {
    private final RestClient client;
    private final ObjectMapper json;
    private final String apiKey;
    private final String chatModel;
    private final String embeddingModel;
    private final int embeddingDimensions;
    private final AtomicReference<ProviderTelemetry> lastTelemetry = new AtomicReference<>();

    public RealAiModelService(RestClient.Builder builder, ObjectMapper json,
                              @Value("${labshare.ai.base-url:https://api.openai.com}") String base,
                              @Value("${labshare.ai.api-key:}") String key,
                              @Value("${labshare.ai.chat-model:gpt-4o-mini}") String chat,
                              @Value("${labshare.ai.embedding-model:text-embedding-3-small}") String embedding,
                              @Value("${labshare.rag.embedding-dimensions:1536}") int dimensions) {
        client = builder.baseUrl(base.endsWith("/") ? base : base + "/").build();
        this.json = json;
        apiKey = key;
        chatModel = chat;
        embeddingModel = embedding;
        embeddingDimensions = dimensions;
    }

    public ResearchRequirement parseResearchRequirement(String text) {
        ensureConfigured();
        String prompt = "Return one JSON object only. Use exactly these enum values: "
                + "taskType one of LLM_FINE_TUNING, LLM_INFERENCE, CV_TRAINING, NLP_TRAINING, CUDA_WORKLOAD, "
                + "DISTRIBUTED_TRAINING, DATA_PREPROCESSING, CPU_INTENSIVE, RAM_INTENSIVE, DOCKER_GPU; "
                + "framework one of PYTORCH, TENSORFLOW, JAX, CUDA, NONE; "
                + "trainingMethod one of QLORA, LORA, FULL_FINE_TUNING, INFERENCE, NOT_APPLICABLE. "
                + "Fields: taskType,framework,modelScale,trainingMethod,requiredGpuMemoryGb,preferredGpuCount,"
                + "minimumGpuCount,requiredCpuCores,requiredMemoryGb,estimatedHours,multiGpuRequired,cudaRequired,"
                + "preferredGpuModels,confidence. Infer conservative positive estimatedHours for every task. For CUDA "
                + "tasks infer positive GPU memory and GPU count when not explicit; for CPU/RAM-only tasks use zero GPU "
                + "memory/count, cudaRequired=false and framework=NONE. Keep multiGpuRequired consistent with GPU counts. "
                + "Input: " + text;
        String content;
        try {
            content = extractJson(completion(prompt));
        } catch (IllegalArgumentException e) {
            lastTelemetry.set(new ProviderTelemetry("requirement", 200, e.getClass().getSimpleName(),
                    e.getMessage().contains("empty") ? "EMPTY_RESPONSE" : "JSON_EXTRACTION_FAILURE", 1, 0));
            throw e;
        }
        try {
            return parseStructuredOutput(json, content);
        } catch (Exception e) {
            String reason = isInvalidEnum(e) ? "INVALID_ENUM" : "JSON_DESERIALIZATION_FAILURE";
            lastTelemetry.set(new ProviderTelemetry("requirement",200,e.getClass().getSimpleName(),reason,1,0));
            throw new IllegalArgumentException(reason + ": invalid structured AI output", e);
        }
    }

    static ResearchRequirement parseStructuredOutput(ObjectMapper mapper, String raw) throws Exception {
        JsonNode parsed = mapper.readTree(extractJson(raw));
        if (!(parsed instanceof ObjectNode object)) throw new IllegalArgumentException("JSON object required");
        normalizeEnum(object, "taskType");
        normalizeEnum(object, "framework");
        normalizeTrainingMethod(object);
        for (String field : List.of("requiredGpuMemoryGb", "preferredGpuCount", "minimumGpuCount",
                "requiredCpuCores", "requiredMemoryGb", "estimatedHours")) normalizeInteger(object, field);
        for (String field : List.of("multiGpuRequired", "cudaRequired")) normalizeBoolean(object, field);
        return mapper.reader().without(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES)
                .forType(ResearchRequirement.class).readValue(object);
    }

    private static void normalizeEnum(ObjectNode object, String field) {
        JsonNode value = object.get(field);
        if (value != null && value.isTextual()) object.put(field, enumToken(value.asText()));
    }

    private static void normalizeTrainingMethod(ObjectNode object) {
        JsonNode value = object.get("trainingMethod");
        if (value == null || value.isNull() || !value.isTextual()) return;
        String token = enumToken(value.asText()).replace("QLORA", "QLORA").replace("LORA", "LORA");
        object.put("trainingMethod", token);
    }

    private static String enumToken(String value) {
        return value.trim().replace('-', '_').replace(' ', '_').toUpperCase(Locale.ROOT);
    }

    private static void normalizeInteger(ObjectNode object, String field) {
        JsonNode value = object.get(field);
        if (value == null || value.isNull() || value.isIntegralNumber()) return;
        if (!value.isTextual()) return;
        String text = value.asText().trim();
        java.util.regex.Matcher matcher = java.util.regex.Pattern.compile("^([+-]?\\d+)\\s*(?:GB|G|小时|小時|HOURS?|H)?$", java.util.regex.Pattern.CASE_INSENSITIVE).matcher(text);
        if (matcher.matches()) object.put(field, Integer.parseInt(matcher.group(1)));
    }

    private static void normalizeBoolean(ObjectNode object, String field) {
        JsonNode value = object.get(field);
        if (value == null || value.isNull() || value.isBoolean() || !value.isTextual()) return;
        switch (value.asText().trim().toLowerCase(Locale.ROOT)) {
            case "true", "yes", "y", "需要", "是" -> object.put(field, true);
            case "false", "no", "n", "不需要", "否" -> object.put(field, false);
            default -> { }
        }
    }

    private static boolean isInvalidEnum(Throwable error) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            String message = String.valueOf(current.getMessage()).toLowerCase(Locale.ROOT);
            if (message.contains("not one of the values accepted for enum") || message.contains("enum class")) return true;
        }
        return false;
    }

    static String extractJson(String raw) {
        if (raw == null || raw.isBlank()) throw new IllegalArgumentException("empty provider response");
        String s = raw.replaceFirst("^\\s*```(?:json)?\\s*", "").replaceFirst("\\s*```\\s*$", "").trim();
        int start=s.indexOf('{'); if(start<0) throw new IllegalArgumentException("JSON object not found");
        int depth=0; boolean quoted=false, escaped=false;
        for(int i=start;i<s.length();i++){char c=s.charAt(i); if(quoted){if(escaped)escaped=false;else if(c=='\\')escaped=true;else if(c=='\"')quoted=false;}else if(c=='\"')quoted=true;else if(c=='{')depth++;else if(c=='}'&&--depth==0)return s.substring(start,i+1);}
        throw new IllegalArgumentException("incomplete JSON object");
    }

    public String chat(String question, List<RetrievedChunk> context) {
        ensureConfigured();
        StringBuilder prompt = new StringBuilder("Answer only from context. If insufficient say 当前知识库中没有足够信息回答该问题。 "
                + "Never invent commands, hosts, accounts or paths. Advisory only.\nQUESTION: ")
                .append(question).append("\nCONTEXT:\n");
        context.forEach(chunk -> prompt.append(chunk.content()).append("\n---\n"));
        return completion(prompt.toString());
    }

    public float[] embed(String text) {
        ensureConfigured();
        long started=System.nanoTime();
        Map<?, ?> body;
        try {
            body = client.post().uri("v1/embeddings")
                    .header("Authorization", "Bearer " + apiKey)
                    .body(Map.of("model", embeddingModel, "input", text, "dimensions", embeddingDimensions))
                    .retrieve().body(Map.class);
        } catch (RestClientResponseException e) {
            lastTelemetry.set(new ProviderTelemetry("embedding",e.getStatusCode().value(),e.getClass().getSimpleName(),"HTTP_ERROR",1,(System.nanoTime()-started)/1_000_000));
            throw new IllegalStateException("real embedding HTTP " + e.getStatusCode().value() + ": " + sanitize(e.getResponseBodyAsString()), e);
        } catch (RuntimeException e) {
            lastTelemetry.set(new ProviderTelemetry("embedding",0,e.getClass().getSimpleName(),"TIMEOUT",1,(System.nanoTime()-started)/1_000_000));
            throw e;
        }
        try {
            List<?> data = (List<?>) body.get("data");
            List<?> values = (List<?>) ((Map<?, ?>) data.get(0)).get("embedding");
            float[] result = new float[values.size()];
            for (int i = 0; i < result.length; i++) result[i] = ((Number) values.get(i)).floatValue();
            lastTelemetry.set(new ProviderTelemetry("embedding",200,null,null,1,(System.nanoTime()-started)/1_000_000));
            return result;
        } catch (Exception e) {
            lastTelemetry.set(new ProviderTelemetry("embedding",200,e.getClass().getSimpleName(),"JSON_PARSE_FAILURE",1,(System.nanoTime()-started)/1_000_000));
            throw new IllegalStateException("invalid embedding response", e);
        }
    }

    public String providerName() { return "openai-compatible"; }
    public ProviderTelemetry lastTelemetry(){return lastTelemetry.get();}

    private String completion(String prompt) {
        long started=System.nanoTime();
        try {
            Map<?, ?> body = client.post().uri("v1/chat/completions")
                    .header("Authorization", "Bearer " + apiKey)
                    .body(Map.of("model", chatModel,
                            "messages", List.of(Map.of("role", "user", "content", prompt)), "temperature", 0))
                    .retrieve().body(Map.class);
            Object choices = body == null ? null : body.get("choices");
            if (!(choices instanceof List<?> list) || list.isEmpty()) { lastTelemetry.set(new ProviderTelemetry("chat",200,"IllegalStateException","EMPTY_RESPONSE",1,(System.nanoTime()-started)/1_000_000)); throw new IllegalStateException("chat response has no choices"); }
            Object message = ((Map<?, ?>) list.get(0)).get("message");
            Object content = message instanceof Map<?, ?> m ? m.get("content") : null;
            if (!(content instanceof String text) || text.isBlank()) { lastTelemetry.set(new ProviderTelemetry("chat",200,"IllegalStateException","EMPTY_RESPONSE",1,(System.nanoTime()-started)/1_000_000)); throw new IllegalStateException("chat response has empty content"); }
            lastTelemetry.set(new ProviderTelemetry("chat",200,null,null,1,(System.nanoTime()-started)/1_000_000)); return text;
        } catch (RestClientResponseException e) {
            lastTelemetry.set(new ProviderTelemetry("chat",e.getStatusCode().value(),e.getClass().getSimpleName(),"HTTP_ERROR",1,(System.nanoTime()-started)/1_000_000));
            throw new IllegalStateException("real chat HTTP " + e.getStatusCode().value() + ": " + sanitize(e.getResponseBodyAsString()), e);
        } catch (RuntimeException e) {
            lastTelemetry.set(new ProviderTelemetry("chat",0,e.getClass().getSimpleName(),"TIMEOUT",1,(System.nanoTime()-started)/1_000_000));
            throw e;
        }
    }

    private void ensureConfigured() {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalStateException("AI_API_KEY is not configured");
    }

    private String sanitize(String body) {
        return body == null ? "" : body.replaceAll("(?i)(api[-_ ]?key|authorization)\\s*[:=]\\s*\\S+", "$1=[REDACTED]").substring(0, Math.min(1000, body.length()));
    }
}
