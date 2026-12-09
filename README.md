# Edge Request Digest

Summarize HTTP traffic from a local request export.

## Quick start

Requires Python 3.11+. No third-party packages.

```sh
python3 app.py sample.json
```

## Triaging HTTP responses

Prepare a JSON array with `method` and integer `status` fields. The report groups traffic by method and status class so you can see whether a change in request volume came with more errors. URLs and client addresses are not needed.

For error triage, run `python3 app.py sample.json --errors-only`.
Run `python3 -m unittest discover -s tests` to check the error view. `requirements.txt` records that no runtime packages are needed.

The CLI reads the specified local JSON file. It does not load integration configuration.
