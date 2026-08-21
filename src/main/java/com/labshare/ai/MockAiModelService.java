package com.labshare.ai;

import com.labshare.rag.RetrievedChunk;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.regex.Pattern;

@Service
public class MockAiModelService implements AiModelService {
    public ResearchRequirement parseResearchRequirement(String text) {
        String lower = text.toLowerCase(Locale.ROOT);
        boolean llm = lower.contains("7b") || lower.contains("大模型") || lower.contains("qlora") || lower.contains("lora");
        boolean vision = lower.contains("yolo") || lower.contains("视觉");
        TaskType type = llm ? TaskType.LLM_FINE_TUNING : vision ? TaskType.COMPUTER_VISION_TRAINING : lower.contains("图算法") ? TaskType.GRAPH_COMPUTING : TaskType.GENERAL_COMPUTE;
        AiFramework framework = lower.contains("tensorflow") ? AiFramework.TENSORFLOW : lower.contains("pytorch") ? AiFramework.PYTORCH : AiFramework.NONE;
        TrainingMethod method = lower.contains("qlora") ? TrainingMethod.QLORA : lower.contains("lora") ? TrainingMethod.LORA : TrainingMethod.NOT_APPLICABLE;
        int memory = number(text, "(\\d+)\\s*(?:gb|g)\\s*(?:显存)?", llm ? 40 : vision ? 24 : 0);
        int hours = number(text, "(\\d+)\\s*(?:小时|hours?|hrs?)", 6);
        int gpuCount = number(text, "(\\d+)\\s*(?:张|块|个)?\\s*(?:gpu|显卡)", memory > 0 ? 1 : 0);
        if (lower.contains("单卡")) gpuCount = 1;
        boolean multi = gpuCount > 1 || lower.contains("多卡");
        return new ResearchRequirement(type, framework, llm ? "7B" : null, method, memory, gpuCount, gpuCount, 0, 0, hours, multi,
                memory > 0 || lower.contains("cuda"), memory >= 40 ? List.of("A100", "A800", "H100") : memory > 0 ? List.of("RTX 4090", "RTX 3090", "A100") : List.of(), new BigDecimal("0.82"));
    }

    public String chat(String question, List<RetrievedChunk> context) {
        if (context.isEmpty()) return "当前知识库中没有足够信息回答该问题。";
        StringBuilder answer = new StringBuilder("根据知识库，建议按以下步骤排查：\n");
        for (int i = 0; i < Math.min(3, context.size()); i++) answer.append(i + 1).append(". ").append(summary(context.get(i).content())).append('\n');
        return answer.append("\nLabShare AI Assistant 仅提供建议；执行 sudo、rm、kill、chmod 或 Docker 管理命令前请由管理员复核。").toString();
    }

    public float[] embed(String text) {
        float[] vector = new float[64];
        for (String token : text.toLowerCase(Locale.ROOT).split("[^\\p{L}\\p{N}]+")) {
            if (token.isBlank()) continue;
            int hash = Arrays.hashCode(token.getBytes(StandardCharsets.UTF_8));
            vector[Math.floorMod(hash, vector.length)] += (hash & 1) == 0 ? 1f : -1f;
        }
        double norm = 0;
        for (float value : vector) norm += value * value;
        if (norm > 0) { float divisor = (float) Math.sqrt(norm); for (int i = 0; i < vector.length; i++) vector[i] /= divisor; }
        return vector;
    }

    public String providerName() { return "deterministic-mock"; }
    private int number(String value, String regex, int fallback) { var matcher = Pattern.compile(regex, Pattern.CASE_INSENSITIVE).matcher(value); return matcher.find() ? Integer.parseInt(matcher.group(1)) : fallback; }
    private String summary(String value) { String clean = value.replaceAll("\\s+", " ").trim(); return clean.substring(0, Math.min(220, clean.length())); }
}
