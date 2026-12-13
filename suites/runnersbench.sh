#!/usr/bin/env bash
# runnersbench.com's CI job, run by its own code (suites/runnersbench/run.py, copied unchanged): the Redis 8 build,
# PostHog's lint, PostHog's type check and Zod's tests, back to back. The board's "CI total" is these four plus two Docker
# builds; this is the four, in seconds, and the same on every runner. Lower is better. Needs Python 3, build-essential and curl.
# Each part's seconds go to "$BENCH_OUT/score.json" and to steps.jsonl as redis, posthog-lint, posthog-typecheck, zod.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
work="${RUNNER_TEMP:-/tmp}/runnersbench"
rm -rf "$work"; mkdir -p "$work"
if ! command -v make >/dev/null; then sudo apt-get update -qq && sudo apt-get install -y -qq build-essential; fi
BENCH_ONLY=compile_redis,posthog_lint,posthog_typecheck,zod_test \
  python3 "$here/suites/runnersbench/run.py" --output "$work/result.json" --workdir "$work"
python3 - "$work/result.json" "$BENCH_OUT" <<'PY'
import json, sys
r = json.load(open(sys.argv[1]))["benchmarks"]
parts = {"redis": "compile_redis", "posthog-lint": "posthog_lint", "posthog-typecheck": "posthog_typecheck", "zod": "zod_test"}
out, bad = {}, []
with open(sys.argv[2] + "/steps.jsonl", "a") as f:
    for name, key in parts.items():
        b = r.get(key) or {}
        s = b.get("seconds")
        out[name] = s
        if s is None:
            bad.append(f"{key}: {b.get('error', 'no result')}")
        else:
            f.write(json.dumps({"step": name, "seconds": round(s, 3), "exit": 0}) + "\n")
total = None if bad else round(sum(out.values()), 3)
json.dump({"metric": "runnersbench_four_parts_s", "parts_s": out, "sum_s": total, "upstream": "lockyer-labs/runnersbench bench/run.py"}, open(sys.argv[2] + "/score.json", "w"))
print(json.dumps({"parts_s": out, "sum_s": total}))
if bad:
    sys.exit("failed: " + "; ".join(bad))
PY
