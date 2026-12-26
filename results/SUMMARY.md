# All results

4 runs, 24 jobs, 2026-12-26T06:23Z to 2026-12-26T06:40Z, started at 1 different UTC hours (06). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-4cpu` | 1/1 | 3.0s | 41.0s | 44.0s | 26.2s | 14.4s | $0.0029 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 30.0s | 33.0s | 18.8s | 9.2s | $0.0055 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 4/4 | 6.5s (5.0–9.0) | 41.0s (40.0–59.0) | 48.5s (45.0–66.0) | 26.8s (21.2–39.3) | 16.8s (14.3–25.0) | – † | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-4cpu` | 3/3 | 4.0s (4.0–4.0) | 37.0s (30.0–38.0) | 41.0s (34.0–42.0) | 26.9s (20.5–27.5) | 15.0s (14.3–15.4) | $0.0027 ($0.0023–$0.0028) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 3/3 | 3.0s (3.0–15.0) | 27.0s (20.0–27.0) | 30.0s (23.0–42.0) | 18.7s (12.5–18.8) | 9.5s (9.3–9.6) | $0.0050 ($0.0038–$0.0070) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 4/4 | 6.5s (6.0–7.0) | 269.5s (248.0–311.0) | 276.0s (254.0–318.0) | 257.8s (230.4–297.6) | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-4cpu` | 4/4 | 3.5s (3.0–4.0) | 156.0s (154.0–184.0) | 160.0s (157.0–187.0) | 147.6s (144.7–174.9) | $0.0107 ($0.0105–$0.0125) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 4/4 | 12.5s (4.0–13.0) | 154.5s (117.0–171.0) | 167.0s (130.0–175.0) | 144.4s (110.9–162.9) | $0.0278 ($0.0217–$0.0292) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.3/15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

