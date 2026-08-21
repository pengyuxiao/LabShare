# Requirement Understanding Report

- Dataset: 100 natural-language computer research/development resource requests
- Usable real-provider samples: 99
- Endpoint success rate: 99%; one client timeout (`REC-048`)
- Fallback rate among completed responses: 0%
- Mean field accuracy: 93.54%; mean field Macro-F1: 93.61%

| Field | Accuracy | Macro Precision | Macro Recall | Macro-F1 |
|---|---:|---:|---:|---:|
| taskType | 0.8990 | 0.9310 | 0.9333 | 0.9183 |
| framework | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| trainingMethod | 0.7778 | 0.7649 | 0.7593 | 0.7621 |
| cudaRequired | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| multiGpuRequired | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

| Numeric field | MAE | Exact match | Hallucinated-field rate |
|---|---:|---:|---:|
| requiredGpuMemoryGb | 0.0000 | 1.0000 | 0.0000 |
| minimumGpuCount | 0.0404 | 0.9798 | 0.0000 |
| estimatedHours | 0.0000 | 1.0000 | 0.0000 |

Ground-truth labels are generated drafts. The 20 highest-priority requirement samples in `../datasets/HUMAN_REVIEW.md` still require human confirmation.
