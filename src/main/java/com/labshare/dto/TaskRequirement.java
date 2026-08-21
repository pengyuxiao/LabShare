package com.labshare.dto;
import jakarta.validation.constraints.*; import java.util.List;
public record TaskRequirement(@NotBlank String taskType, String framework, @Min(0) Integer requiredGpuMemory, @Min(0) Integer requiredGpuCount, @Min(0) Integer requiredCpuCores, @Min(0) Integer requiredMemoryGb, @Min(1) Integer estimatedHours, List<String> preferredGpuModels) {}
