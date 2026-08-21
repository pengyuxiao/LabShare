# LabShare Evaluation

This directory contains versioned datasets, executable evaluation scripts, and measured results. Run `python evaluation/scripts/generate_datasets.py` to reproduce dataset drafts. Real-AI measurements must use `AI_MODE=real`; fallback samples are excluded from real-provider quality scores and counted separately.

Standard metrics: Accuracy, Precision, Recall, Macro-F1, MAE, exact-match rate, hallucinated-field rate, Precision/Recall/NDCG at K, MRR, latency percentiles, throughput, and error/rejection rates. `HUMAN_REVIEW.md` is a stratified review subset rather than a request to inspect every record.
