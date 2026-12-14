# Wire the hitch probe into the archived 50-actor QA fixture

On exact legacy fixture SHA-256 `8176b0fe1e75eec8d8d0630005fc11544c9cacbfccc43d28dc343c69f54b0bd6`:

```sh
node wire.cjs LEGACY_DRAW_FIXTURE.js ../hitch-probe/probe.cjs > instrumented-fixture.js
node check.cjs instrumented-fixture.js
```

The generated fixture uses one observer and reports timestamps for retained hitch intervals, while retaining the old `long` duration array for existing consumers. It drains observer records on both successful completion and draw failure; unsupported observer is explicit. Fixture SHA is `aff7b9fe78d7f70f8e4867a97af107dbdda260d32863b96ce1d4b675c0a01b27`. On the exact old fixture the test failed with one buffered record left; the generated one passes all three simulated runner checks. The 233/60 ms pair in the automated test is synthetic and does **not** attribute the historical 233 ms pause.

This is for a disposable, authorized QA session. Reuse requires the runner to restart the native simulation just as before. Observer reports may arrive later than the final RAF callback; zero overlap is not evidence of no long task. No arena source, live environment, private asset, new browser/Android measurement, or release change.
