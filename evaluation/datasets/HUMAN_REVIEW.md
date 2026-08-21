# HUMAN REVIEW SAMPLE

只需复核下列分层抽样记录；完整数据保存在同目录 JSON。

## Requirement

### REQ-001
- Query: 明天下午，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-006
- Query: 明天下午，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-011
- Query: 本周实验需要：使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-016
- Query: 本周实验需要：用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-021
- Query: 请帮我安排资源，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-026
- Query: 请帮我安排资源，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-031
- Query: 有一项开发任务：使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-036
- Query: 有一项开发任务：用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-041
- Query: 研究组计划使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-046
- Query: 研究组计划用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-051
- Query: 我准备使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-056
- Query: 我准备用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-061
- Query: 临时需要使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-066
- Query: 临时需要用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-071
- Query: 为了复现实验，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-076
- Query: 为了复现实验，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-081
- Query: 接下来想使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-086
- Query: 接下来想用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-091
- Query: 今晚要使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"taskType": "LLM_FINE_TUNING", "framework": "PYTORCH", "trainingMethod": "QLORA", "requiredGpuMemoryGb": 48, "minimumGpuCount": 2, "estimatedHours": 10, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REQ-096
- Query: 今晚要用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"taskType": "DISTRIBUTED_TRAINING", "framework": "PYTORCH", "trainingMethod": "FULL_FINE_TUNING", "requiredGpuMemoryGb": 24, "minimumGpuCount": 4, "estimatedHours": 12, "cudaRequired": true, "multiGpuRequired": true}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

## Recommendation

### REC-001
- Query: 明天下午，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-006
- Query: 明天下午，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-011
- Query: 本周实验需要：使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-016
- Query: 本周实验需要：用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-021
- Query: 请帮我安排资源，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-026
- Query: 请帮我安排资源，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-031
- Query: 有一项开发任务：使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-036
- Query: 有一项开发任务：用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-041
- Query: 研究组计划使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-046
- Query: 研究组计划用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-051
- Query: 我准备使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-056
- Query: 我准备用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-061
- Query: 临时需要使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-066
- Query: 临时需要用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-071
- Query: 为了复现实验，使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-076
- Query: 为了复现实验，用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-081
- Query: 接下来想使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-086
- Query: 接下来想用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-091
- Query: 今晚要使用 PyTorch QLoRA 微调 7B 模型，需要 48GB 显存、2 张 GPU，预计 10 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### REC-096
- Query: 今晚要用 PyTorch DDP 做四卡训练，每卡 24G，预计持续 12 小时
- Generated Ground Truth: `{"1": 0, "2": 0, "3": 3, "4": 0, "5": 0}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

## RAG QA

### RAG-001
- Query: A100 Server Usage Guide 中关于“The A100 node provides 80 GB GPU”应如何处理？
- Generated Ground Truth: `{"document": "A100-Server-Usage-Guide.md", "answer": "The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-005
- Query: A100 Server Usage Guide 中关于“The A100 node provides 80 GB GPU”应如何处理？
- Generated Ground Truth: `{"document": "A100-Server-Usage-Guide.md", "answer": "The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-009
- Query: CUDA Installation Guide 中关于“CUDA compatibility depends on th”应如何处理？
- Generated Ground Truth: `{"document": "CUDA-Installation-Guide.md", "answer": "CUDA compatibility depends on the NVIDIA driver, runtime, compiler toolkit, and framework build. Application users should prefer the laboratory module or container image instead of modifying the host driver. Check driver capability with `nvidia-smi` and framework runtime information from Python. Installing a newer toolkit does not upgrade the kernel driver. Host-level installation requires administrator review."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-013
- Query: CUDA OOM Troubleshooting 中关于“First identify whether failure o”应如何处理？
- Generated Ground Truth: `{"document": "CUDA-OOM-Troubleshooting.md", "answer": "First identify whether failure occurs during model loading, forward pass, backward pass, or optimizer update. Reduce micro-batch size, use gradient accumulation, enable mixed precision, gradient checkpointing, or parameter-efficient methods such as QLoRA. Inspect tensor lifetimes and avoid retaining computation graphs. For fragmented memory, review allocator settings supported by the installed PyTorch version. Never kill processes outside your allocation."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-017
- Query: Docker GPU Usage Guide 中关于“Use an approved CUDA base image ”应如何处理？
- Generated Ground Truth: `{"document": "Docker-GPU-Usage-Guide.md", "answer": "Use an approved CUDA base image and request only assigned GPUs through the NVIDIA container runtime. Mount project and dataset directories explicitly; avoid mounting sensitive host paths. Pin image tags or digests for reproducibility. Containers share the host kernel and do not replace reservation controls. Docker and sudo commands are advisory examples and require local administrator policy approval."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-021
- Query: GPU Resource Reservation Policy 中关于“Reservations must describe task ”应如何处理？
- Generated Ground Truth: `{"document": "GPU-Resource-Reservation-Policy.md", "answer": "Reservations must describe task type, expected duration, GPU memory, GPU count, and software environment. Use the smallest resource that safely satisfies the task. Cancel unused reservations promptly. Finished and expired reservations release capacity; waiting users may receive a ten-minute offer. Users must confirm an offer before it expires and must not access GPUs outside their allocation."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-025
- Query: GPU Resource Reservation Policy 中关于“Reservations must describe task ”应如何处理？
- Generated Ground Truth: `{"document": "GPU-Resource-Reservation-Policy.md", "answer": "Reservations must describe task type, expected duration, GPU memory, GPU count, and software environment. Use the smallest resource that safely satisfies the task. Cancel unused reservations promptly. Finished and expired reservations release capacity; waiting users may receive a ten-minute offer. Users must confirm an offer before it expires and must not access GPUs outside their allocation."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-029
- Query: NCCL Multi GPU Troubleshooting 中关于“Confirm every process sees the i”应如何处理？
- Generated Ground Truth: `{"document": "NCCL-Multi-GPU-Troubleshooting.md", "answer": "Confirm every process sees the intended GPU set and that rank, world size, and local rank are consistent. Check matching CUDA, NCCL, and framework versions across nodes. Timeouts often indicate a failed rank, blocked interface, or inconsistent rendezvous configuration. Capture concise NCCL diagnostics without logging credentials. Do not invent interface names; use the cluster's documented network configuration."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-033
- Query: PyTorch Environment Setup 中关于“Create an isolated Python enviro”应如何处理？
- Generated Ground Truth: `{"document": "PyTorch-Environment-Setup.md", "answer": "Create an isolated Python environment and install the PyTorch build matching the supported CUDA runtime. Validate with `torch.cuda.is_available()`, then print the PyTorch and CUDA versions. Reproduce environments with a pinned requirements or lock file. A driver/runtime mismatch commonly appears as an unavailable GPU or unsupported kernel; compare the server guide before changing packages."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-037
- Query: RTX 4090 Workstation Guide 中关于“The RTX 4090 has 24 GB GPU memor”应如何处理？
- Generated Ground Truth: `{"document": "RTX-4090-Workstation-Guide.md", "answer": "The RTX 4090 has 24 GB GPU memory and is suitable for computer-vision training, inference, and smaller fine-tuning jobs. Prefer it over an H100 when the task comfortably fits in 24 GB. Confirm that the installed NVIDIA driver supports the selected CUDA runtime. Store datasets on shared storage and place temporary checkpoints in the assigned workspace rather than the system disk."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-041
- Query: Slurm Job Submission Guide 中关于“Specify the GPU count, CPU cores”应如何处理？
- Generated Ground Truth: `{"document": "Slurm-Job-Submission-Guide.md", "answer": "Specify the GPU count, CPU cores, memory, wall time, partition, and output path in the job script. Request realistic limits so the scheduler can place the job efficiently. Use `squeue` to inspect state and `sacct` for completed-job accounting. A pending reason explains unavailable resources or policy limits. Cancel only jobs that belong to your account."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-045
- Query: Slurm Job Submission Guide 中关于“Specify the GPU count, CPU cores”应如何处理？
- Generated Ground Truth: `{"document": "Slurm-Job-Submission-Guide.md", "answer": "Specify the GPU count, CPU cores, memory, wall time, partition, and output path in the job script. Request realistic limits so the scheduler can place the job efficiently. Use `squeue` to inspect state and `sacct` for completed-job accounting. A pending reason explains unavailable resources or policy limits. Cancel only jobs that belong to your account."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-049
- Query: SSH Usage Guide 中关于“Use a personal SSH key protected”应如何处理？
- Generated Ground Truth: `{"document": "SSH-Usage-Guide.md", "answer": "Use a personal SSH key protected by a passphrase and the hostname supplied by the laboratory. Do not share private keys or embed credentials in scripts. Use an SSH config alias for approved usernames and ports. Long-running work should be submitted through the scheduler rather than depending on an interactive terminal. Report host-key changes instead of bypassing verification."}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-053
- Query: 细胞培养基怎样更换？
- Generated Ground Truth: `{"document": null, "answer": "当前知识库中没有足够信息回答该问题。"}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。

### RAG-057
- Query: PCR 引物怎样设计？
- Generated Ground Truth: `{"document": null, "answer": "当前知识库中没有足够信息回答该问题。"}`
- Reason for Review: 分层边界样本或数值/相关性判断，需人工确认。
