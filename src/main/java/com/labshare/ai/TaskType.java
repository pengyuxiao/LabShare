package com.labshare.ai;

public enum TaskType {
    LLM_FINE_TUNING,
    LLM_INFERENCE,
    CV_TRAINING,
    NLP_TRAINING,
    CUDA_WORKLOAD,
    DISTRIBUTED_TRAINING,
    DATA_PREPROCESSING,
    CPU_INTENSIVE,
    RAM_INTENSIVE,
    DOCKER_GPU,
    // Kept for backward compatibility with existing clients.
    COMPUTER_VISION_TRAINING,
    GRAPH_COMPUTING,
    GENERAL_COMPUTE
}
