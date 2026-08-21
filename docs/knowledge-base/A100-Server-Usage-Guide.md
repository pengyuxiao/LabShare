# A100 Server Usage Guide
## Environment
The A100 node provides 80 GB GPU memory and is intended for large-model training. Verify the assigned reservation, select the documented CUDA module, and activate the project virtual environment before starting. Use `nvidia-smi` only for inspection; do not terminate another user's process.
## CUDA OOM
Record allocated and reserved memory, reduce batch size, enable gradient accumulation or checkpointing, and use mixed precision where numerically safe. Clear references to unused tensors. Do not assume an OOM is fixed by killing unrelated processes; contact the administrator when observed usage does not match the reservation.
