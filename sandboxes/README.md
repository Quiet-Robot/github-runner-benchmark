# Sandbox tests

Three tests that public benchmarks also run, on Quiet Robot sandboxes with 2 vCPUs and 4 GB, in one script with
no dependencies: [sandbox-tests.mjs](sandbox-tests.mjs).

| Test | How it is timed | Whose test |
|---|---|---|
| `start` | From the create request to the output of the first command. One sandbox at a time | [AIMultiple](https://aimultiple.com/ai-agent-sandbox) |
| `resume` | From the resume request to the output of the next command, after a pause of `PAUSE_MINUTES`. The program that was running must still be running, with its memory | [AIMultiple](https://aimultiple.com/ai-agent-sandbox) |
| `cpu` | 7-Zip's own benchmark (`7zzs b`), its total rating in MIPS, on one thread (single-core performance) and on both, on Performance | [BoxRouter](https://boxrouter.ai/benchmarks) |

AIMultiple describes its method but doesn't publish the code, so the first two follow the description. The 7-Zip file
is the one BoxRouter uses, checked by its SHA-256.

## Run it yourself

You need Node 22 or later and an API key of your own organization. It makes about 140 small sandboxes and deletes
each one when its test ends. They are billed like any other.

```bash
QR_API_KEY=... node sandboxes/sandbox-tests.mjs
```

`TESTS=start` runs one test, `ROUNDS` sets how many rounds of 20 starts and 4 CPU runs, and `PAUSE_MINUTES` is 60, as in
AIMultiple's test. Every try is written to `sandbox-tests.json`, failed ones too.

How far you are from the sandbox is part of the time to start, so run it from where your code runs.
