# Phase 2 verification results

Date: 2026-08-18, Java 25 runtime compiling with Java 17 release target, H2 `dev-lite` profile.

## In-process concurrency integration test

Command:

```powershell
mvn clean test
```

Observed output:

```text
CONCURRENCY capacity=1 total=50 reserved=1 waiting=49 oversold=0
CONCURRENCY capacity=4 total=50 reserved=4 waiting=46 oversold=0
Tests run: 12, Failures: 0, Errors: 0, Skipped: 0
```

The test uses 50 `CompletableFuture` tasks, an `ExecutorService`, and paired `CountDownLatch` barriers so requests enter the same critical section concurrently. Overlap, adjacent interval, and duplicate-user cases are separate integration tests.

## HTTP performance benchmarks

Not executed in this environment because the Docker CLI is not installed, so a real MySQL/Redis/RabbitMQ stack could not be started. Reproducible scripts are provided in `scripts/`; no latency or cache speedup numbers are invented here.
