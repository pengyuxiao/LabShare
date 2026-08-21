package com.labshare.rag;import jakarta.validation.constraints.*;public record RagChatRequest(@NotBlank @Size(max=2000) String question,Long resourceId,@Min(1) @Max(10) Integer topK){}
