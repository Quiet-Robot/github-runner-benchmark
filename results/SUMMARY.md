# All results

2 runs, 12 jobs, 2026-12-26T06:23Z to 2026-12-26T06:29Z, started at 1 different UTC hours (06). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-4cpu` | 1/1 | 3.0s | 41.0s | 44.0s | 26.2s | 14.4s | $0.0029 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 30.0s | 33.0s | 18.8s | 9.2s | $0.0055 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 6.0s (5.0–7.0) | 49.5s (40.0–59.0) | 55.5s (45.0–66.0) | 30.3s (21.2–39.3) | 19.6s (14.3–25.0) | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor |
| `quietrobot-4cpu` | 1/1 | 4.0s | 38.0s | 42.0s | 27.5s | 15.4s | $0.0028 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 15.0s | 27.0s | 42.0s | 18.8s | 9.6s | $0.0070 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 6.5s (6.0–7.0) | 269.5s (253.0–286.0) | 276.0s (259.0–293.0) | 257.8s (241.8–273.7) | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-4cpu` | 2/2 | 3.5s (3.0–4.0) | 155.0s (154.0–156.0) | 158.5s (157.0–160.0) | 146.1s (144.7–147.5) | $0.0106 ($0.0105–$0.0107) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 2/2 | 8.0s (4.0–12.0) | 160.0s (149.0–171.0) | 168.0s (161.0–175.0) | 152.7s (142.5–162.9) | $0.0280 ($0.0268–$0.0292) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

