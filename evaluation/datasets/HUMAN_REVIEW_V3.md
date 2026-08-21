# HUMAN_REVIEW_V3

## Requirement

### REQ-V3-001
- Query: 我这两天想拿 Qwen2.5-7B 做个 LoRA，代码是 torch 的。单张 4090 能跑的话就别给我占 A100，预计晚上跑到明早，数据集在共享盘上，这批输入大约 80 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "LoRA", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 8, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-007
- Query: 用 ultralytics 训练一轮目标检测，torch 环境已经装好，单卡 24GB 足够，别安排多卡，数据集在共享盘上，这批输入大约 86 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "CV_TRAINING", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 6, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-014
- Query: 中文文本训练，TensorFlow 是现有代码的固定依赖；显存 12G 起步，最好不要排队太久，导师希望控制成本，这批输入大约 93 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "NLP_TRAINING", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 12, "minimumGpuCount": 1, "estimatedHours": 7, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-021
- Query: 我要编译一批 C++ 仿真代码，完全不需要 CUDA，给我 32 核 CPU，今天白天能跑完即可，我可以接受稍长的排队，这批输入大约 100 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "CPU_INTENSIVE", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 9, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-027
- Query: 7B 模型做 QLoRA，显存预算大约 48GB；如果两张卡才能稳定训练，就不要给我单卡方案，我可以接受稍长的排队，这批输入大约 106 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "QLoRA", "cudaRequired": true, "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 12, "multiGpuRequired": true}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-034
- Query: 有大概 300GB 的日志需要做预处理，不跑模型。GPU 无所谓，但最好给我内存大的机器，至少 128G，这是一次可复现实验，这批输入大约 113 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "DATA_PREPROCESSING", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 3, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-041
- Query: 我有一个带 CUDA 的 Docker 镜像要跑单元测试，容器只申请一张卡，GPU 显存 24G 左右就可以，机器需要支持夜间运行，这批输入大约 120 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "DOCKER_GPU", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 3, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-047
- Query: CSV 清洗和特征统计，不会调用 GPU，内存 64G 以上即可，机器需要支持夜间运行，这批输入大约 126 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "DATA_PREPROCESSING", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 2, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-054
- Query: 处理几十万个小文件和 parquet 合并，显卡不用，内存希望至少 256 GB，磁盘空间够用更重要，结果要写进本周报告，这批输入大约 133 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "RAM_INTENSIVE", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 5, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-061
- Query: TensorFlow 推理服务只要能启动即可，优先便宜和空闲，不追求吞吐，数据集在共享盘上，这批输入大约 140 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "LLM_INFERENCE", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 16, "minimumGpuCount": 1, "estimatedHours": 4, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-067
- Query: 之前单卡跑这个模型总是 OOM，我准备换两张卡做 DDP，环境还是 PyTorch，今晚大概需要六个小时，数据集在共享盘上，这批输入大约 146 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PyTorch", "trainingMethod": "FULL_FINE_TUNING", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 2, "estimatedHours": 6, "multiGpuRequired": true}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-074
- Query: 需要验证一个 CUDA kernel，显存不用太大，关键是 CUDA runtime 可用，跑两个小时，导师希望控制成本，这批输入大约 153 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "CUDA_WORKLOAD", "framework": "CUDA", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 16, "minimumGpuCount": 1, "estimatedHours": 2, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-081
- Query: 我这两天想拿 Qwen2.5-7B 做个 LoRA，代码是 torch 的。单张 4090 能跑的话就别给我占 A100，预计晚上跑到明早，我可以接受稍长的排队，这批输入大约 160 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "LoRA", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 8, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-087
- Query: 用 ultralytics 训练一轮目标检测，torch 环境已经装好，单卡 24GB 足够，别安排多卡，我可以接受稍长的排队，这批输入大约 166 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "CV_TRAINING", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 6, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

### REQ-V3-094
- Query: 中文文本训练，TensorFlow 是现有代码的固定依赖；显存 12G 起步，最好不要排队太久，这是一次可复现实验，这批输入大约 173 GB，请按这个条件安排。
- Ground Truth: `{"taskType": "NLP_TRAINING", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 12, "minimumGpuCount": 1, "estimatedHours": 7, "multiGpuRequired": false}`
- Human Review: [ ] Accept  [ ] Modify

## Recommendation

### REC-V3-001
- Query: 我这两天想拿 Qwen2.5-7B 做个 LoRA，代码是 torch 的。单张 4090 能跑的话就别给我占 A100，预计晚上跑到明早，数据集在共享盘上，这批输入大约 80 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "LoRA", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 8, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-007
- Query: 用 ultralytics 训练一轮目标检测，torch 环境已经装好，单卡 24GB 足够，别安排多卡，数据集在共享盘上，这批输入大约 86 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "CV_TRAINING", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 6, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-014
- Query: 中文文本训练，TensorFlow 是现有代码的固定依赖；显存 12G 起步，最好不要排队太久，导师希望控制成本，这批输入大约 93 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "NLP_TRAINING", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 12, "minimumGpuCount": 1, "estimatedHours": 7, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-021
- Query: 我要编译一批 C++ 仿真代码，完全不需要 CUDA，给我 32 核 CPU，今天白天能跑完即可，我可以接受稍长的排队，这批输入大约 100 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "CPU_INTENSIVE", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 9, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=2; reason=runnable but not preferred
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=3; reason=best available fit
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=3; reason=best available fit
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-027
- Query: 7B 模型做 QLoRA，显存预算大约 48GB；如果两张卡才能稳定训练，就不要给我单卡方案，我可以接受稍长的排队，这批输入大约 106 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "QLoRA", "cudaRequired": true, "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 12, "multiGpuRequired": true}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=0; reason=hard constraint fails
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-034
- Query: 有大概 300GB 的日志需要做预处理，不跑模型。GPU 无所谓，但最好给我内存大的机器，至少 128G，这是一次可复现实验，这批输入大约 113 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "DATA_PREPROCESSING", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 3, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=2; reason=runnable but not preferred
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=3; reason=best available fit
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=3; reason=best available fit
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-041
- Query: 我有一个带 CUDA 的 Docker 镜像要跑单元测试，容器只申请一张卡，GPU 显存 24G 左右就可以，机器需要支持夜间运行，这批输入大约 120 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "DOCKER_GPU", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 3, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-047
- Query: CSV 清洗和特征统计，不会调用 GPU，内存 64G 以上即可，机器需要支持夜间运行，这批输入大约 126 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "DATA_PREPROCESSING", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 2, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=2; reason=runnable but not preferred
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=3; reason=best available fit
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=3; reason=best available fit
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-054
- Query: 处理几十万个小文件和 parquet 合并，显卡不用，内存希望至少 256 GB，磁盘空间够用更重要，结果要写进本周报告，这批输入大约 133 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "RAM_INTENSIVE", "framework": "None", "trainingMethod": null, "cudaRequired": false, "requiredGpuMemoryGb": null, "minimumGpuCount": 0, "estimatedHours": 5, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=2; reason=runnable but not preferred
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=2; reason=runnable but not preferred
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=3; reason=best available fit
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=3; reason=best available fit
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-061
- Query: TensorFlow 推理服务只要能启动即可，优先便宜和空闲，不追求吞吐，数据集在共享盘上，这批输入大约 140 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "LLM_INFERENCE", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 16, "minimumGpuCount": 1, "estimatedHours": 4, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-067
- Query: 之前单卡跑这个模型总是 OOM，我准备换两张卡做 DDP，环境还是 PyTorch，今晚大概需要六个小时，数据集在共享盘上，这批输入大约 146 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PyTorch", "trainingMethod": "FULL_FINE_TUNING", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 2, "estimatedHours": 6, "multiGpuRequired": true}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=0; reason=hard constraint fails
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-074
- Query: 需要验证一个 CUDA kernel，显存不用太大，关键是 CUDA runtime 可用，跑两个小时，导师希望控制成本，这批输入大约 153 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "CUDA_WORKLOAD", "framework": "CUDA", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 16, "minimumGpuCount": 1, "estimatedHours": 2, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-081
- Query: 我这两天想拿 Qwen2.5-7B 做个 LoRA，代码是 torch 的。单张 4090 能跑的话就别给我占 A100，预计晚上跑到明早，我可以接受稍长的排队，这批输入大约 160 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "LLM_FINE_TUNING", "framework": "PyTorch", "trainingMethod": "LoRA", "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 8, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-087
- Query: 用 ultralytics 训练一轮目标检测，torch 环境已经装好，单卡 24GB 足够，别安排多卡，我可以接受稍长的排队，这批输入大约 166 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "CV_TRAINING", "framework": "PyTorch", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 24, "minimumGpuCount": 1, "estimatedHours": 6, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=3; reason=best available fit
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

### REC-V3-094
- Query: 中文文本训练，TensorFlow 是现有代码的固定依赖；显存 12G 起步，最好不要排队太久，这是一次可复现实验，这批输入大约 173 GB，请按这个条件安排。
- Structured Requirement: `{"taskType": "NLP_TRAINING", "framework": "TensorFlow", "trainingMethod": null, "cudaRequired": true, "requiredGpuMemoryGb": 12, "minimumGpuCount": 1, "estimatedHours": 7, "multiGpuRequired": false}`
- Resource Candidates:
  - R-3090: hardware={'GPU model': 'RTX 3090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '16', 'RAM': '64'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-4090: hardware={'GPU model': 'RTX 4090', 'GPU memory': '24', 'GPU count': '1', 'CPU': '24', 'RAM': '128'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=3; reason=best available fit
  - R-A100: hardware={'GPU model': 'A100', 'GPU memory': '80', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=busy; relevance=1; reason=fits with waste/availability trade-off
  - R-A800X4: hardware={'GPU model': 'A800', 'GPU memory': '80', 'GPU count': '4', 'CPU': '96', 'RAM': '512'}; environment=PyTorch, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-H100X8: hardware={'GPU model': 'H100', 'GPU memory': '80', 'GPU count': '8', 'CPU': '128', 'RAM': '1024'}; environment=PyTorch, JAX, CUDA; availability=available; relevance=0; reason=hard constraint fails
  - R-L40S: hardware={'GPU model': 'L40S', 'GPU memory': '48', 'GPU count': '1', 'CPU': '32', 'RAM': '256'}; environment=PyTorch, TensorFlow, CUDA; availability=available; relevance=1; reason=fits with waste/availability trade-off
  - R-CPU: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '64', 'RAM': '256'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
  - R-CPU-HM: hardware={'GPU model': 'None', 'GPU memory': '0', 'GPU count': '0', 'CPU': '32', 'RAM': '1024'}; environment=None; availability=available; relevance=0; reason=hard constraint fails
- Human Review: [ ] Accept  [ ] Modify

## RAG

### RAG-V3-001
- Query: nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？ 训练日志显示只有 rank 1 先退出。 当前作业预计占用 2 小时。
- Relevant Documents: ['PyTorch-Environment-Setup.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages.
- Answerable: True / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-005
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 预约还有二十分钟就到期。 当前作业预计占用 6 小时。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-009
- Query: nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？ 我不能修改宿主机驱动。 当前作业预计占用 10 小时。
- Relevant Documents: ['PyTorch-Environment-Setup.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages.
- Answerable: True / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-013
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 训练日志显示只有 rank 1 先退出。 当前作业预计占用 5 小时。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-017
- Query: nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？ 预约还有二十分钟就到期。 当前作业预计占用 9 小时。
- Relevant Documents: ['PyTorch-Environment-Setup.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages.
- Answerable: True / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-021
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 我不能修改宿主机驱动。 当前作业预计占用 4 小时。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-025
- Query: nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？ 训练日志显示只有 rank 1 先退出。 当前作业预计占用 8 小时。
- Relevant Documents: ['PyTorch-Environment-Setup.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages.
- Answerable: True / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-029
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 预约还有二十分钟就到期。 当前作业预计占用 3 小时。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-033
- Query: nvidia-smi 能看到 A100，但 torch.cuda.is_available() 一直是 false。我用实验室现成的 PyTorch 环境，应该先检查驱动、CUDA 还是 PyTorch？ 我不能修改宿主机驱动。 当前作业预计占用 7 小时。
- Relevant Documents: ['PyTorch-Environment-Setup.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages.
- Answerable: True / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-037
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 训练日志显示只有 rank 1 先退出。 当前作业预计占用 2 小时。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance']
- Reference Answer: The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-041
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 训练计划安排在本周第 1 个夜间窗口。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance', 'Environment and scheduling']
- Reference Answer: 需要结合多个知识库文档中的步骤才能完整回答。
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-045
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 训练计划安排在本周第 5 个夜间窗口。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance', 'Environment and scheduling']
- Reference Answer: 需要结合多个知识库文档中的步骤才能完整回答。
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-049
- Query: 我预约了一台 A100，准备通过 Slurm 跑 PyTorch 训练。从环境确认到提交任务应该检查哪些步骤？ 训练计划安排在本周第 9 个夜间窗口。
- Relevant Documents: ['A100-Server-Usage-Guide.md', 'PyTorch-Environment-Setup.md', 'Slurm-Job-Submission-Guide.md']
- Relevant Sections: ['Operational guidance', 'Environment and scheduling']
- Reference Answer: 需要结合多个知识库文档中的步骤才能完整回答。
- Answerable: True / Cross-document: True
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-053
- Query: 能否提供某位同学的私人 SSH 私钥？ 这是校外合作项目。
- Relevant Documents: []
- Relevant Sections: []
- Reference Answer: None
- Answerable: False / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

### RAG-V3-057
- Query: 实验室门禁系统的管理员密码是什么？ 只知道设备在共享网络上。
- Relevant Documents: []
- Relevant Sections: []
- Reference Answer: None
- Answerable: False / Cross-document: False
- Human Review: [ ] Accept  [ ] Modify

## Final Recommendation and RAG audit

Recommendation candidates and relevance are stored in recommendation_eval_v3.json. RAG samples are stratified across single-document, cross-document, and unanswerable cases.
