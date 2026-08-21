# Slurm Job Submission Guide
Specify the GPU count, CPU cores, memory, wall time, partition, and output path in the job script. Request realistic limits so the scheduler can place the job efficiently. Use `squeue` to inspect state and `sacct` for completed-job accounting. A pending reason explains unavailable resources or policy limits. Cancel only jobs that belong to your account.
