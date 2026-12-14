# V328 private Android staging and unsigned AAB gate

Tracks seller-disclosure candidate `f63b2c2f`: exact private HTML `0cfaa994b55302c83635c46ef18135189dca3ec4f340130227d51d93638a9e11`, 121662283 bytes, sales off. Previous `4782a508` build input/recovery is now stale for this branch. No game data in this repo.

```sh
python3 -m unittest discover -s qa/v328-visual-performance/final-aab-gate-20261214 -v
python3 qa/v328-visual-performance/final-aab-gate-20261214/prepare_android.py /private/source.html EXPECTED_CODE /private/new-stage
python3 qa/v328-visual-performance/final-aab-gate-20261214/verify_aab.py /private/app.aab --bundletool /local/bundletool.jar --version-code EXPECTED_CODE --version-name EXPECTED_NAME
```

Confirm the version code separately. Staging rejects any input outside the exact pin and changes only the title/meta version. The AAB validator rejects stale source, mismatched versions, debug manifests, nonzero major version, and JAR signature entries. It requires bundletool's own structure and manifest checks from the actual AAB, not a sidecar receipt. It does not prove the runtime opens that asset; verify by launch on a test device.

19 local fixtures pass; neither the real private HTML nor a real Android bundle is included, built, or verified here. No Play, sales or live changes. To return to prior-pinned checker use `62204167`.
