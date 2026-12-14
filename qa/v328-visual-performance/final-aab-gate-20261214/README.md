# V328 unsigned AAB check (QA only)

Companion to the private final union in `feefde94` (HTML `4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93`, 121660769 bytes). This tool does not build, sign, install, or upload a bundle.

```sh
python3 -m unittest discover -s qa/v328-visual-performance/final-aab-gate-20261214 -v
python3 qa/v328-visual-performance/final-aab-gate-20261214/verify_aab.py /path/to/private.aab --bundletool /path/to/bundletool.jar --version-code EXPECTED_CODE --version-name EXPECTED_NAME
```

Supply the intentional Android version from the build plan, not an inferred version. The tool reads the manifest from the **same** AAB via bundletool; it requires the expected app ID, code/name, min SDK 24 and target SDK 36, version-only staged HTML whose title/meta rollback yields the exact approved bytes, no JAR signature material, and valid ZIP structure/CRC. It reports checksums for handoff, without writing any files.

16 local fixture tests pass. Bundletool calls are mocked in those tests; a real bundle, real manifest validation, real device, matches and Play are **not** verified here. No assets, credentials or private links committed. Delete or revert these three QA files to roll back; no build pipeline or game change.

Aligned with staging `85d3a4ad`. Release manifest must not be debuggable and `versionCodeMajor` must be absent or zero. Reports both staged and original SHA-256; unstaged HTML is rejected. This is not native-wrapper provenance or launch validation.
