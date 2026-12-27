# December 27, 2026: builds and sandbox tests from public benchmarks

5 rounds of each job on GitHub's runner and on Quiet Robot Ultra, both with 4 vCPU and 16 GB. We set the number of rounds before
the first one. Every round is here, slow ones included.

| Job | GitHub (`ubuntu-latest`) | Quiet Robot Ultra (`quietrobot-ultra`) |
|---|---|---|
| RunsOn's Node build | **105.0 s** (83.4 to 110.1) | **42.9 s** (40.5 to 44.5) |
| RunsOn's Rust build | **190.9 s** (176.3 to 335.1) | **100.2 s** (99.2 to 100.7) |
| RunnersBench Docker build from scratch | **256.7 s** (192.2 to 274.5) | **104.8 s** (103.9 to 108.9) |
| The same build after a one-file edit | **63.1 s** (47.3 to 65.2) | **28.7 s** (27.0 to 30.4) |

Median, then the fastest and slowest round. Lower is better.

## RunsOn's Node build

opencode: toolchain, clone, install and type check. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Ultra |
|---|---|---|---|
| 1, 02:38 UTC | [52045577034](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52045577034) | 106.8 s | 40.5 s |
| 2, 02:43 UTC | [52046005126](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046005126) | 101.4 s | 41.4 s |
| 3, 02:48 UTC | [52046542072](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046542072) | 83.4 s | 43.5 s |
| 4, 02:53 UTC | [52047094209](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047094209) | 110.1 s | 42.9 s |
| 5, 02:54 UTC | [52047144466](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047144466) | 105.0 s | 44.5 s |
| **Median** | | **105.0 s** | **42.9 s** |

## RunsOn's Rust build

spotify-player: packages, toolchain, format check, tests and two lint passes. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Ultra |
|---|---|---|---|
| 1, 02:38 UTC | [52045577034](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52045577034) | 335.1 s | 100.7 s |
| 2, 02:43 UTC | [52046005126](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046005126) | 176.3 s | 100.5 s |
| 3, 02:48 UTC | [52046542072](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046542072) | 190.9 s | 99.2 s |
| 4, 02:53 UTC | [52047094209](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047094209) | 187.5 s | 99.2 s |
| 5, 02:54 UTC | [52047144466](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047144466) | 239.0 s | 100.2 s |
| **Median** | | **190.9 s** | **100.2 s** |

## RunnersBench Docker build from scratch

Plausible Analytics, no cache. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Ultra |
|---|---|---|---|
| 1, 02:38 UTC | [52045578956](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52045578956) | 256.7 s | 108.9 s |
| 2, 02:43 UTC | [52046007043](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046007043) | 274.5 s | 104.8 s |
| 3, 02:48 UTC | [52046543929](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046543929) | 254.2 s | 105.6 s |
| 4, 02:54 UTC | [52047146349](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047146349) | 192.2 s | 104.7 s |
| 5, 03:03 UTC | [52048071585](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52048071585) | 268.3 s | 103.9 s |
| **Median** | | **256.7 s** | **104.8 s** |

## The same build after a one-file edit

A fresh runner, layers from the Actions cache. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Ultra |
|---|---|---|---|
| 1, 02:38 UTC | [52045578956](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52045578956) | 47.3 s | 27.2 s |
| 2, 02:43 UTC | [52046007043](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046007043) | 51.3 s | 28.7 s |
| 3, 02:48 UTC | [52046543929](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046543929) | 65.0 s | 27.0 s |
| 4, 02:54 UTC | [52047146349](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52047146349) | 65.2 s | 30.4 s |
| 5, 03:03 UTC | [52048071585](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52048071585) | 63.1 s | 29.2 s |
| **Median** | | **63.1 s** | **28.7 s** |

## Where that puts Ultra

Our medians, placed among the times each benchmark publishes for 4 vCPU x64 runners, as read on December 27, 2026. We counted
ourselves. These are our own runs: neither benchmark lists us yet.

| Test | Quiet Robot Ultra | Place | Around it | GitHub there |
|---|---|---|---|---|
| [RunsOn](https://runs-on.com/benchmarks/), Node | 42.9 s | 2nd of 22 | Avrea 38, Namespace 43, StarSling 43 | 115 s |
| [RunsOn](https://runs-on.com/benchmarks/), Rust | 100.2 s | 3rd of 23 | Avrea 85, StarSling 96.5, Namespace 100.5, RunsOn 100.5 | 232.5 s |
| [RunnersBench](https://runnersbench.com), Docker from scratch | 104.8 s | 2nd of 33 | Coreload 103.3, RunsOn 106.1, Tuist 110.8 | 191.6 s |
| [RunnersBench](https://runnersbench.com), CI total | 213 s | 3rd of 29 | Coreload 198, RunsOn 211, Tuist 216 | 612 s |

- RunsOn's times are the medians of its own runs since December 10. Counting only those since December 20 moves some of the others by a few
  seconds. RunnersBench's are of December 23, the middle of three runs.
- The CI total adds three medians of ours: the four-part job of [December 26](../2026-12-26/README.md) (80 s) and the two Docker
  builds above.
- A gap of a second or two is a tie. On Node we are level with Namespace and StarSling, on Rust with Namespace and RunsOn.
- Our best Node and Rust runs are of [December 25](../2026-12-25/README.md): 40.5 s (2nd of 22) and 96 s (2nd of 23, level with
  StarSling), two runs each. When we quote a best run, we say which day it is from.

## Sandboxes

The [sandbox tests](../../sandboxes/README.md), on sandboxes with 2 vCPUs and 4 GB. Five rounds of 20 starts and four 7-Zip runs, then
20 sandboxes resumed after an hour. No try failed. They ran in a private repository, so there is no public log: every try is in
[sandboxes.json](sandboxes.json).

| Test | Quiet Robot | Tries | Place | Around it |
|---|---|---|---|---|
| AIMultiple, start a sandbox, Eco | **0.38 s** (0.35 to 0.84) | 100 | level with Novita for 1st of 12 | Novita 0.38, E2B 0.45 |
| AIMultiple, resume after a 1 hour pause, Eco | **0.50 s** (0.46 to 1.69) | 20 | 3rd of 9 | E2B 0.21, Novita 0.43, Sail 0.57 |
| BoxRouter, single-core performance (7-Zip, one thread), on our Performance size | **8,027 MIPS** (6,536 to 8,350) | 20 | 2nd of 15 | Archil 8,173, Beam 7,841 |
| BoxRouter, performance on both vCPUs (7-Zip, two threads), on our Performance size | **17,047 MIPS** (13,200 to 18,464) | 20 | 3rd of 15, level with Beam | Archil 19,795, Beam 17,079, Daytona 16,382 |

Medians, then the lowest and highest try. For seconds, lower is better. For MIPS, higher is better. Their times are the ones AIMultiple
published on December 16 and BoxRouter on December 7. Neither lists us yet.

| Round | Start, median | Start, range | Single-core, MIPS | Both vCPUs, MIPS |
|---|---|---|---|---|
| 1, 02:42 UTC | 0.38 s | 0.35 to 0.84 s | 8,114 | 16,816 |
| 2, 02:46 UTC | 0.38 s | 0.36 to 0.59 s | 8,111 | 17,304 |
| 3, 02:51 UTC | 0.39 s | 0.35 to 0.75 s | 7,703 | 17,622 |
| 4, 02:55 UTC | 0.39 s | 0.36 to 0.54 s | 7,908 | 17,848 |
| 5, 02:59 UTC | 0.38 s | 0.35 to 0.52 s | 7,420 | 13,640 |

- Our best starts are of [December 25](../2026-12-25/README.md): 0.36 s over 20 starts, 1st of 12. Our best single-core performance is
  8,294 MIPS over 3 runs, on December 24.
- On two threads this is our best run. On December 24 we had 13,613 MIPS, 7th of 15.

## Read this before quoting a number

- `ubuntu-latest` in a public repository is GitHub's free 4 vCPU runner. In a private repository it is a smaller, paid one.
- GitHub hands out different processors from one job to the next, and its time moves with them. In the first Rust round, installing
  system packages alone took it 102 s.
- Eco, our low-price size, shares its CPU. Its builds are not in this set. The sandbox starts and resumes are on Eco.
- The RunsOn times are the steps it times, downloads included. The Docker times are the build itself.
- Round 2 of the Node and Rust builds shows as failed on GitHub. All four builds in it passed. The last step, which saves the results
  table to the branch, hit a merge conflict.
- All the builds ran within an hour, and so did the sandbox starts and CPU runs. Another day can differ: run it yourself.

The same numbers as data: [results.json](results.json) for the builds, [sandboxes.json](sandboxes.json) for the sandboxes. How each job works: [the main README](../../README.md#suites).
