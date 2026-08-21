package com.labshare;

import com.labshare.rag.*;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import static org.assertj.core.api.Assertions.assertThat;

class RagChatServiceTest extends IntegrationTestBase {
    @Autowired RagChatService service;

    @Test void answerContainsSourcesAndAdvisoryGuard() {
        var response = service.chat(new RagChatRequest("A100 上 PyTorch CUDA OOM 怎么排查？", 1L, 4));
        assertThat(response.sources()).isNotEmpty();
        assertThat(response.answer()).contains("仅提供建议");
        assertThat(response.advisoryOnly()).isTrue();
    }

    @Test void refusesQuestionWithoutContext() {
        var response = service.chat(new RagChatRequest("量子化学试剂如何配制？", null, 4));
        assertThat(response.answer()).contains("没有足够信息");
    }
}
