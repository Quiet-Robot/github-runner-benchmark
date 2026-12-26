# All results

5 runs, 30 jobs, 2026-12-26T06:23Z to 2026-12-26T06:45Z, started at 1 different UTC hours (06). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-4cpu` | 1/1 | 3.0s | 41.0s | 44.0s | 26.2s | 14.4s | $0.0029 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 30.0s | 33.0s | 18.8s | 9.2s | $0.0055 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 7.0s (5.4–13.8) | 41.0s (40.4–54.2) | 50.0s (45.8–65.2) | 27.4s (23.2–34.7) | 15.8s (14.7–22.3) | – † | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-4cpu` | 4/4 | 4.0s (3.0–4.0) | 35.5s (30.0–38.0) | 39.0s (34.0–42.0) | 24.8s (20.5–27.5) | 15.2s (14.3–16.2) | $0.0026 ($0.0023–$0.0028) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 4/4 | 8.5s (3.0–15.0) | 23.5s (20.0–27.0) | 32.0s (23.0–42.0) | 15.7s (12.5–18.8) | 9.5s (9.3–9.7) | $0.0053 ($0.0038–$0.0070) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 6.0s (5.4–7.0) | 281.0s (250.0–301.0) | 286.0s (256.0–308.0) | 263.4s (235.0–288.0) | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6973P-C; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-4cpu` | 5/5 | 3.0s (3.0–4.0) | 156.0s (154.8–183.2) | 160.0s (158.2–186.2) | 147.8s (145.8–174.2) | $0.0107 ($0.0105–$0.0124) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 5/5 | 12.0s (3.4–13.0) | 149.0s (115.8–166.6) | 161.0s (122.8–174.2) | 142.5s (110.4–156.3) | $0.0268 ($0.0205–$0.0290) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.3/15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

