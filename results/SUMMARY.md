# All results

1 runs, 6 jobs, 2026-12-26T06:23Z to 2026-12-26T06:23Z, started at 1 different UTC hours (06). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-4cpu` | 1/1 | 3.0s | 41.0s | 44.0s | 26.2s | 14.4s | $0.0029 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 30.0s | 33.0s | 18.8s | 9.2s | $0.0055 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 5.0s | 40.0s | 45.0s | 21.2s | 14.3s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V45 96-Core Processor |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 286.0s | 293.0s | 273.7s | – † | 4 vCPU, 15.6 GB, Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-4cpu` | 1/1 | 3.0s | 154.0s | 157.0s | 144.7s | $0.0105 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 12.0s | 149.0s | 161.0s | 142.5s | $0.0268 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

