#!/usr/bin/env python3
"""Turns the workflow inputs into the bench job matrix.

Reads RUNNERS, SUITES, TRIALS from the environment (empty on a scheduled run,
which then uses the defaults) and writes `matrix` to $GITHUB_OUTPUT.
"""
import json
import os
import re
import sys

# boat needs a paid plan for CI jobs, so it is not a default;
# name boat-small or boat in `runners` to include it.
DEFAULT_RUNNERS = "ubuntu-latest,quietrobot-2cpu,quietrobot-4cpu,quietrobot-performance-4cpu,quietrobot-ultra"
SUITES = ["noop", "small-test", "build", "v8-tooling", "docker", "runnersbench", "runson-node", "runson-rust"]
# The heavy ones, minutes of work and up to 16 GB of memory: ask for them by name.
BY_NAME = {"runnersbench", "runson-node", "runson-rust"}
DEFAULT_SUITES = ",".join(s for s in SUITES if s not in BY_NAME)
LABEL = re.compile(r"^[a-z0-9][a-z0-9._/=-]{0,80}$")


def split(value: str, default: str) -> list[str]:
    items = [x.strip() for x in (value or default).split(",") if x.strip()]
    return list(dict.fromkeys(items))


def main() -> int:
    runners = split(os.environ.get("RUNNERS", ""), DEFAULT_RUNNERS)
    suites = split(os.environ.get("SUITES", ""), DEFAULT_SUITES)
    trials = int(os.environ.get("TRIALS") or 1)

    bad = [r for r in runners if not LABEL.match(r)]
    if bad:
        sys.exit(f"Not a runner label: {bad}")
    unknown = [s for s in suites if s not in SUITES]
    if unknown:
        sys.exit(f"Unknown suite {unknown}; choose from {SUITES}")
    if not 1 <= trials <= 5:
        sys.exit("trials must be 1 to 5 (more trials: dispatch again, or turn on the schedule)")

    include = [
        {"runner": r, "suite": s, "trial": t}
        for t in range(1, trials + 1)
        for s in suites
        for r in runners
    ]
    if len(include) > 256:
        sys.exit(f"{len(include)} jobs is more than GitHub's 256 per matrix")

    out = os.environ.get("GITHUB_OUTPUT")
    line = "matrix=" + json.dumps({"include": include}, separators=(",", ":"))
    if out:
        with open(out, "a") as f:
            f.write(line + "\n")
    print(f"{len(include)} jobs: runners={runners} suites={suites} trials={trials}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
