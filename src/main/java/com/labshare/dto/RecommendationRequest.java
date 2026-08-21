package com.labshare.dto;
import jakarta.validation.Valid; import jakarta.validation.constraints.*;
public record RecommendationRequest(@NotNull @Valid TaskRequirement requirement, @Min(1) @Max(20) Integer topK) { public int effectiveTopK() { return topK == null ? 5 : topK; } }
