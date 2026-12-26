# Latest run

[Run 51909334863](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51909334863), 2026-12-26T06:29Z, workflow_dispatch, note: Round 2 of 5, December 26.

### This run

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 59.0s | 66.0s | 39.3s | 25.0s | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-4cpu` | 1/1 | 4.0s | 38.0s | 42.0s | 27.5s | 15.4s | $0.0028 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 15.0s | 27.0s | 42.0s | 18.8s | 9.6s | $0.0070 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 6.0s | 253.0s | 259.0s | 241.8s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-4cpu` | 1/1 | 4.0s | 156.0s | 160.0s | 147.5s | $0.0107 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 4.0s | 171.0s | 175.0s | 162.9s | $0.0292 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

