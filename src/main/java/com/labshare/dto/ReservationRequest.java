package com.labshare.dto;
import jakarta.validation.constraints.*; import java.time.LocalDateTime;
public record ReservationRequest(@NotNull Long resourceId, @NotNull @Future LocalDateTime startTime, @NotNull @Future LocalDateTime endTime, @NotBlank String taskType, @Size(max=1000) String taskDescription, @Min(0) Integer requiredGpuMemory, @Min(0) Integer requiredGpuCount, @Min(0) Integer requiredCpuCores, @Min(0) Integer requiredMemoryGb, @Min(1) Integer capacity) {}
