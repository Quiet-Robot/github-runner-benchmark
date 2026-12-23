# Latest run

[Run 51404969335](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51404969335), 2026-12-23T18:19Z, workflow_dispatch, note: 2026-12-23 e3e6ff0c, tests and build round 1.

### This run

**small-test**: Express 5.1.0: clone, npm ci, npm test

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | test step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 6.0s | 18.0s | 24.0s | 6.7s | 3.2s | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-2cpu` | 1/1 | 3.0s | 16.0s | 19.0s | 4.8s | 2.2s | $0.0006 | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 7.0s | 26.0s | 33.0s | 9.4s | 4.8s | $0.0022 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 7.0s | 24.0s | 31.0s | 7.4s | 3.6s | $0.0037 | 4 vCPU, 15.6 GB, AMD EPYC |

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-2cpu` | 1/1 | 3.0s | 50.0s | 53.0s | 34.3s | 20.1s | $0.0018 | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 3.0s | 45.0s | 48.0s | 29.4s | 15.5s | $0.0032 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 7.0s | 75.0s | 82.0s | 50.3s | 32.6s | $0.0098 | 4 vCPU, 15.6 GB, AMD EPYC |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 5.0s | 49.0s | 54.0s | 23.4s | 17.3s | – † | 4 vCPU, 15.6 GB, Intel(R) Xeon(R) 6973P-C |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

