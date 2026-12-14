# V328 QA helper: timestamped hitch evidence

The previous render fixture recorded Long Task durations without start times and disconnected without draining pending records. Neither empty data nor a duration alone can explain a specific rAF gap. This file is QA instrumentation only and is not part of the game.

In an already-authorized render fixture, load the probe source in the same execution scope as the draw fixture. Instantiate `createProbe()` before scheduling the first frame; after each completed draw, record `probe.frame(rafTimestamp, performanceStart, performanceEnd)` using the same document's performance clock. Call `finish()` once before returning metrics. It drains pending observer records before disconnect and reports overlap clipped to each retained rAF interval. Correlation is not causal attribution; a zero overlap does not exclude GPU, compositor, scheduler, garbage collection, or shorter work. Null means unavailable/truncated trace, not no work.

`node check.cjs` exercises four simulated telemetry cases. No new rendered match, frame rate, or Android measurement is claimed.

## Existing evidence, not a rerun

In the archived controlled 50-actor/120-second render fixture (raw JSON SHA-256 `bca93a4616689475ab6307b899ea232e63f2dfe5038f72e487f00053fbf5eaf5`), the 233.3 ms interval was 100,962.6–101,195.9 ms. Adjacent draw callbacks took 9.4 and 3.1 ms; the largest measured draw, 23.6 ms, occurred in a different interval at 22,232.4 ms. Sparse host RSS checkpoints and an empty legacy observer array cannot attribute that hitch. This is not a natural match or C55 benchmark.
