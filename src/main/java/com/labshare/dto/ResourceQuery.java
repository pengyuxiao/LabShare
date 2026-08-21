package com.labshare.dto;
public record ResourceQuery(String resourceType, String gpuModel, Integer minGpuMemory, Integer minGpuCount, Integer minCpuCores, Integer minMemoryGb, String framework, String status) {}
