package com.labshare.ai;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

class RealAiModelServiceParsingTest {
    private final ObjectMapper json = new ObjectMapper();

    private static final String VALID = """
            {"taskType":"LLM_FINE_TUNING","framework":"PYTORCH","trainingMethod":"QLORA",
             "requiredGpuMemoryGb":48,"preferredGpuCount":2,"minimumGpuCount":1,
             "estimatedHours":10,"multiGpuRequired":true,"cudaRequired":true,"confidence":0.9}
            """;

    @Test void parsesPureJson() throws Exception {
        assertThat(parse(VALID).taskType()).isEqualTo(TaskType.LLM_FINE_TUNING);
    }

    @Test void parsesFencedJson() throws Exception {
        assertThat(parse("```json\n" + VALID + "\n```").framework()).isEqualTo(AiFramework.PYTORCH);
    }

    @Test void extractsJsonWithLeadingAndTrailingText() throws Exception {
        assertThat(parse("解析结果如下：\n" + VALID + "\n以上是结果。\n").estimatedHours()).isEqualTo(10);
    }

    @Test void extractionIgnoresBracesInsideStrings() throws Exception {
        assertThat(parse(VALID.replace("\"confidence\":0.9", "\"modelScale\":\"7B {chat}\",\"confidence\":0.9")).modelScale())
                .isEqualTo("7B {chat}");
    }

    @Test void normalizesEnumCaseAndTrainingVariants() throws Exception {
        ResearchRequirement value = parse(VALID.replace("LLM_FINE_TUNING", "llm_fine_tuning")
                .replace("PYTORCH", "PyTorch").replace("QLORA", "qLoRa"));
        assertThat(value.taskType()).isEqualTo(TaskType.LLM_FINE_TUNING);
        assertThat(value.framework()).isEqualTo(AiFramework.PYTORCH);
        assertThat(value.trainingMethod()).isEqualTo(TrainingMethod.QLORA);
        assertThat(parse(VALID.replace("QLORA", "LoRA")).trainingMethod()).isEqualTo(TrainingMethod.LORA);
    }

    @Test void normalizesSafeNumericStrings() throws Exception {
        ResearchRequirement value = parse(VALID.replace("48", "\"48GB\"")
                .replace("\"preferredGpuCount\":2", "\"preferredGpuCount\":\"2\"")
                .replace("\"estimatedHours\":10", "\"estimatedHours\":\"10小时\""));
        assertThat(value.requiredGpuMemoryGb()).isEqualTo(48);
        assertThat(value.preferredGpuCount()).isEqualTo(2);
        assertThat(value.estimatedHours()).isEqualTo(10);
    }

    @Test void normalizesUnambiguousBooleanStrings() throws Exception {
        ResearchRequirement value = parse(VALID.replace("\"multiGpuRequired\":true", "\"multiGpuRequired\":\"yes\"")
                .replace("\"cudaRequired\":true", "\"cudaRequired\":\"需要\""));
        assertThat(value.multiGpuRequired()).isTrue();
        assertThat(value.cudaRequired()).isTrue();
    }

    @Test void acceptsMissingNullOptionalAndUnknownFields() throws Exception {
        String minimal = """
                {"taskType":"CPU_INTENSIVE","framework":"NONE","estimatedHours":2,
                 "modelScale":null,"unexpected":"ignored"}
                """;
        ResearchRequirement value = parse(minimal);
        assertThat(value.taskType()).isEqualTo(TaskType.CPU_INTENSIVE);
        assertThat(value.trainingMethod()).isNull();
        assertThat(value.modelScale()).isNull();
    }

    @Test void rejectsInvalidEnumMalformedAndEmptyResponses() {
        assertThatThrownBy(() -> parse(VALID.replace("PYTORCH", "COBOL"))).hasMessageContaining("AiFramework");
        assertThatThrownBy(() -> parse("prefix {broken")) .hasMessageContaining("incomplete JSON object");
        assertThatThrownBy(() -> parse("  ")).hasMessageContaining("empty provider response");
    }

    @Test void validatorRejectsTrueDataErrorsAndMissingRequiredTaskType() throws Exception {
        RequirementValidator validator = new RequirementValidator();
        assertThatThrownBy(() -> validator.validate(parse(VALID.replace("\"preferredGpuCount\":2", "\"preferredGpuCount\":-8"))))
                .hasMessageContaining("GPU count");
        assertThatThrownBy(() -> validator.validate(parse(VALID.replace("\"estimatedHours\":10", "\"estimatedHours\":-20"))))
                .hasMessageContaining("estimatedHours");
        assertThatThrownBy(() -> validator.validate(parse(VALID.replace("\"taskType\":\"LLM_FINE_TUNING\",", ""))))
                .hasMessageContaining("required");
    }

    @Test void validatorAcceptsCpuAndRamOnlyWorkloads() throws Exception {
        RequirementValidator validator = new RequirementValidator();
        ResearchRequirement cpu = parse("""
                {"taskType":"DATA_PREPROCESSING","framework":"NONE","trainingMethod":null,
                 "requiredGpuMemoryGb":0,"minimumGpuCount":0,"preferredGpuCount":0,
                 "estimatedHours":3,"multiGpuRequired":false,"cudaRequired":false}
                """);
        assertThat(validator.validate(cpu)).isSameAs(cpu);
    }

    private ResearchRequirement parse(String raw) throws Exception {
        return RealAiModelService.parseStructuredOutput(json, raw);
    }
}
