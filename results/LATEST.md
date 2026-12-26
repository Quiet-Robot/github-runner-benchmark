# Latest run

[Run 51909867283](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909867283), 2026-12-26T06:34Z, workflow_dispatch, note: Round 3 of 5, December 26.

### This run

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 6.0s | 41.0s | 47.0s | 27.4s | 18.3s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-4cpu` | 1/1 | 4.0s | 37.0s | 41.0s | 26.9s | 15.0s | $0.0027 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 27.0s | 30.0s | 18.7s | 9.5s | $0.0050 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 311.0s | 318.0s | 297.6s | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-4cpu` | 1/1 | 4.0s | 156.0s | 160.0s | 147.8s | $0.0107 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 13.0s | 117.0s | 130.0s | 110.9s | $0.0217 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

