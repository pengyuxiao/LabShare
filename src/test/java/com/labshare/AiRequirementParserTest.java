package com.labshare;

import com.labshare.ai.*;
import org.junit.jupiter.api.Test;
import static org.assertj.core.api.Assertions.assertThat;

class AiRequirementParserTest {
    @Test void parsesChineseMultiGpuRequirementIntoStrongTypes() {
        var result = new MockAiModelService().parseResearchRequirement(
                "使用 PyTorch QLoRA 微调 7B 大模型，需要 48GB 显存、2 张 GPU，预计 10 小时");
        assertThat(result.taskType()).isEqualTo(TaskType.LLM_FINE_TUNING);
        assertThat(result.framework()).isEqualTo(AiFramework.PYTORCH);
        assertThat(result.trainingMethod()).isEqualTo(TrainingMethod.QLORA);
        assertThat(result.requiredGpuMemoryGb()).isEqualTo(48);
        assertThat(result.preferredGpuCount()).isEqualTo(2);
        assertThat(result.estimatedHours()).isEqualTo(10);
        assertThat(result.multiGpuRequired()).isTrue();
    }
}
