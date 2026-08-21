package com.labshare.ai;
public record ProviderTelemetry(String requestType,int httpStatus,String exceptionType,String failureStage,int attempt,long latencyMs) {}
