# B07 physical Android / Realme C55 acceptance remains OPEN

Current cloud inventory exposes only an OpenAI-managed machine, not a physical Android or desktop relay. Cloud checks saw neither `adb`/emulator CLI, SDK paths, hardware `/dev/dri`, nor `/dev/kvm`. Default Chromium earlier exposed SwiftShader feature probe only, no actual WebGL battle draws. Browser Canvas/RAF, JS heap, classic snapshot and environment traces are useful controls, not app RSS/PSS, physical display cadence, listener counts across app process death or phone thermal evidence. Prior V317 workflow reconstructs exact older V317 (or its WebView fallback); builds `com.arenaforgepro.game.v317test` debug APK and boots an emulator. Do not point current test evidence at that earlier package or claim it is current DEV.

## Required inputs (not executed)

- One actual Realme C55 or clearly labeled comparable physical spare. A suitable authorized data connection/Android debugging setup if reading counters; no request for credentials or personal app data. Identify anonymized device model, Android build and active Android System WebView provider/version; do not save unique device serials.
- Two **private QA-only** APK artifacts, baseline and exact current candidate (e.g. current HTML under test `6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930`, repin if integration moves). Check SHA-256 of embedded `assets/www/index.html`, package/build mode, and APK checksum. Use isolated local consenting guest/QA slots; not a Play upload, not live, not a request to build/distribute now.
- Keep same physical phone, display refresh mode, power saver, thermal start, matching stock settings and scene/setup for A/B. Record CSS viewport and DPR as actually reported; physical viewport need not equal QA desktop 740×360 or 800×360. Distinguish Canvas submitted call, actual successful WebGL draws/renderer, and compositor-presented app frames.

## Measurements

1. Capture cold process launch→visible boot→first rendered battle, warm return and first atlas/attack. Collect three balanced repeats with same route. Log app/frame metrics plus actual WebView source and native total process memory separately, avoiding network matchmaking in the perf comparison.
2. Record natural 10 complete sequential mixed matches, at least one crowded section, normal result/home/reentry and one background/resume. Sample post-result settled home on the same states. Track presented frame intervals/P95, sustained FPS, jank/stall count, renderer failure, crashes, heat/load; use Android frame tracing (or verified equivalent) rather than inferring native frames solely from JS RAF.
3. At the same settled boundaries collect app + candidate-owned WebView renderer memory with Android PSS (e.g. authorized `dumpsys meminfo` scoped to under-test processes). Separate V8 heap/bitmap counts from native backed surfaces, and normalize cooldown/thermal state. Observe whether warm plateau holds rather than comparing different battle scenes. Preserve original payload and quality.

Target is ≥30 FPS on agreed C55 mixed route without reproducible candidate-only blank/corrupt frames, crashes/OOM or sustained increasing memory across identical warm checkpoints. If native trace/renderer attribution is unavailable, preserve observed evidence and leave that gate open; emulator and Chrome recordings can never close the physical gate.
