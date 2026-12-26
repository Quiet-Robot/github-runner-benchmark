# Latest run

[Run 51911008762](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51911008762), 2026-12-26T06:45Z, workflow_dispatch, note: Round 5 of 5, December 26.

### This run

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 17.0s | 47.0s | 64.0s | 27.6s | 15.8s | – † | 4 vCPU, 15.3 GB, Intel(R) Xeon(R) 6975P-C |
| `quietrobot-4cpu` | 1/1 | 3.0s | 34.0s | 37.0s | 22.8s | 16.2s | $0.0025 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 14.0s | 20.0s | 34.0s | 12.8s | 9.7s | $0.0057 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 5.0s | 281.0s | 286.0s | 263.4s | – † | 4 vCPU, 15.6 GB, Intel(R) Xeon(R) 6973P-C |
| `quietrobot-4cpu` | 1/1 | 3.0s | 182.0s | 185.0s | 173.2s | $0.0123 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 115.0s | 118.0s | 110.0s | $0.0197 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.3 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

