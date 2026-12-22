# Tests

## Run manifest contract tests

The sample is synthetic and is not evidence from a real production run.

```bash
python3 -m venv /tmp/wuchon-adaptive-test-venv
. /tmp/wuchon-adaptive-test-venv/bin/activate
python -m pip install -r tests/requirements.txt
python -m unittest discover -s tests -p 'test_*.py' -v
```

The test suite checks that the Draft 2020-12 schema is well-formed, the example manifest validates, and malformed or secret-bearing input is rejected. It does not test video analysis, Drive permissions, rendering, upload, or the production workflow.

Before adding media integration tests, use only authorized test footage, document the baseline, and keep the test isolated from active production.
