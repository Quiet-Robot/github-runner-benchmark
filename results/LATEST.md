# Latest run

[Run 51910480218](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51910480218), 2026-12-26T06:40Z, workflow_dispatch, note: Round 4 of 5, December 26.

### This run

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 9.0s | 41.0s | 50.0s | 26.1s | 15.3s | – † | 4 vCPU, 15.3 GB, Intel(R) Xeon(R) 6975P-C |
| `quietrobot-4cpu` | 1/1 | 4.0s | 30.0s | 34.0s | 20.5s | 14.3s | $0.0023 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 20.0s | 23.0s | 12.5s | 9.3s | $0.0038 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 6.0s | 248.0s | 254.0s | 230.4s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-4cpu` | 1/1 | 3.0s | 184.0s | 187.0s | 174.9s | $0.0125 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 13.0s | 160.0s | 173.0s | 146.3s | $0.0288 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.3 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

