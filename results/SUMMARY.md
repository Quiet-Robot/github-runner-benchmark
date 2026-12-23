# All results

4 runs, 20 jobs, 2026-12-23T18:15Z to 2026-12-23T18:19Z, started at 1 different UTC hours (18). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 3/3 | 7.0s (5.0–23.0) | 8.0s (6.0–13.0) | 13.0s (13.0–36.0) | 0.0s (0.0–0.0) | – † | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 3/3 | 4.0s (3.0–4.0) | 8.0s (7.0–8.0) | 11.0s (11.0–12.0) | 0.0s (0.0–0.0) | $0.0004 ($0.0004–$0.0004) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 3/3 | 4.0s (4.0–7.0) | 7.0s (6.0–9.0) | 11.0s (10.0–16.0) | 0.0s (0.0–0.0) | $0.0007 ($0.0007–$0.0011) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 3/3 | 7.0s (6.0–8.0) | 8.0s (7.0–8.0) | 15.0s (14.0–15.0) | 0.0s (0.0–0.0) | $0.0018 ($0.0017–$0.0018) | 4 vCPU, 15.6 GB, AMD EPYC |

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

† `ubuntu-latest` ran on 4 vCPU, 15.3/15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

