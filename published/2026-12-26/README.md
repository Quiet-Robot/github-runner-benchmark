# December 26, 2026: GitHub, Quiet Robot Eco and Ultra

5 rounds, one after another, each with one job of each kind on each runner. Every round is here, slow ones
included. All three runners had 4 vCPU and 16 GB.

| Job | GitHub (`ubuntu-latest`) | Quiet Robot Eco (`quietrobot-4cpu`) | Quiet Robot Ultra (`quietrobot-ultra`) |
|---|---|---|---|
| RunnersBench, four parts: Redis 8 build, PostHog lint and type check, Zod tests | **173 s** (169 to 229) | **114 s** (111 to 116) | **80 s** (80 to 80) |
| TypeScript build: `npx hereby local` on TypeScript 5.7.3 | **15.8 s** (14.3 to 25.0) | **15.0 s** (14.3 to 16.2) | **9.5 s** (9.2 to 9.7) |

Median, then the fastest and slowest round.

## RunnersBench, four parts

Redis 8 build, PostHog lint and type check, Zod tests. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Eco | Quiet Robot Ultra |
|---|---|---|---|---|
| 1, 06:23 UTC | [51908776153](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51908776153) | 216 s | 111 s | 80 s |
| 2, 06:29 UTC | [51909334863](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909334863) | 169 s | 113 s | 80 s |
| 3, 06:34 UTC | [51909867283](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909867283) | 229 s | 114 s | 80 s |
| 4, 06:40 UTC | [51910480218](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51910480218) | 170 s | 116 s | 80 s |
| 5, 06:45 UTC | [51911008762](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51911008762) | 173 s | 114 s | 80 s |
| **Median** | | **173 s** | **114 s** | **80 s** |

## TypeScript build

`npx hereby local` on TypeScript 5.7.3. Seconds, lower is better.

| Round | Log | GitHub | Quiet Robot Eco | Quiet Robot Ultra |
|---|---|---|---|---|
| 1, 06:23 UTC | [51908776153](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51908776153) | 14.3 s | 14.4 s | 9.2 s |
| 2, 06:29 UTC | [51909334863](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909334863) | 25.0 s | 15.4 s | 9.6 s |
| 3, 06:34 UTC | [51909867283](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909867283) | 18.3 s | 15.0 s | 9.5 s |
| 4, 06:40 UTC | [51910480218](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51910480218) | 15.3 s | 14.3 s | 9.3 s |
| 5, 06:45 UTC | [51911008762](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51911008762) | 15.8 s | 16.2 s | 9.7 s |
| **Median** | | **15.8 s** | **15.0 s** | **9.5 s** |
## Read this before quoting a number

- `ubuntu-latest` in a public repository is GitHub's free 4 vCPU runner. In a private repository it is a smaller,
  paid one with 2 vCPU, which this test does not cover.
- GitHub hands out different processors from one job to the next, and its time moves with them. The log of each
  job says which it got.
- Eco shares its CPU, and a job can land on a slower machine than the ones in these rounds.
- These times are the work itself. Queueing, checkout, installs and downloads are left out.
- All rounds ran within the same hour. Another day can differ: run it yourself.

The same numbers as data: [results.json](results.json). How each job works: [the main README](../../README.md#suites).
