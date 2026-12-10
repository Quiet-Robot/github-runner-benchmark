# All results

3 runs, 30 jobs, 2026-12-10T04:29Z to 2026-12-10T04:52Z, started at 1 different UTC hours (04). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 3/3 | 2.0s (1.0–3.0) | 8.0s (8.0–10.0) | 11.0s (9.0–12.0) | 0.0s (0.0–0.0) | $0.0060 ($0.0060–$0.0060) | 2/4 vCPU, 7.7/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor |
| `boat-small` | 0/1 | 8.0s | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-2cpu` | 3/3 | 28.0s (26.0–259.0) | 7.0s (7.0–8.0) | 35.0s (34.0–266.0) | 0.0s (0.0–0.0) | $0.0009 ($0.0008–$0.0066) | 2 vCPU, 3.8 GB, AMD EPYC; Intel(R) Xeon(R) Processor @ 2.30GHz |
| `quietrobot-4cpu` | 1/1 | 191.0s | 7.0s | 198.0s | 0.0s | $0.0099 | 4 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 57.0s | 8.0s | 65.0s | 0.0s | $0.0078 | 4 vCPU, 15.6 GB, AMD EPYC |

**small-test**: Express 5.1.0: clone, npm ci, npm test

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | test step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 1.0s (1.0–1.0) | 18.5s (18.0–19.0) | 19.5s (19.0–20.0) | 5.2s (5.1–5.2) | 2.4s (2.3–2.5) | $0.0060 ($0.0060–$0.0060) | 2/4 vCPU, 7.7/15.6 GB, AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor |
| `quietrobot-2cpu` | 2/2 | 112.5s (33.0–192.0) | 33.5s (33.0–34.0) | 146.0s (66.0–226.0) | 7.7s (7.0–8.5) | 3.6s (3.3–3.9) | $0.0036 ($0.0016–$0.0056) | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 0/1 | 0.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-performance-4cpu` | 0/1 | 0.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 77.0s | 79.0s | 54.8s | 37.8s | $0.0120 | 2 vCPU, 7.7 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-2cpu` | 1/1 | 227.0s | 88.0s | 315.0s | 56.5s | 31.4s | $0.0079 | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 116.0s | 79.0s | 195.0s | 52.3s | 26.8s | $0.0097 | 4 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 0/1 | 0.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

**v8-tooling**: V8 Web Tooling Benchmark 0.5.3, Node 22.23.1 (higher is better)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | runs/s | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 2.0s (2.0–2.0) | 296.0s (242.0–350.0) | 298.0s (244.0–352.0) | 278.6s (223.9–333.4) | 12.97 (9.75–16.19) | $0.0330 ($0.0300–$0.0360) | 2 vCPU, 7.7 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor |
| `boat-small` | 0/1 | 8.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-2cpu` | 2/2 | 28.0s (25.0–31.0) | 368.0s (358.0–378.0) | 396.0s (389.0–403.0) | 344.5s (335.0–354.0) | 9.37 (9.25–9.50) | $0.0099 ($0.0097–$0.0101) | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 246.0s | 302.0s | 548.0s | 267.7s | 11.55 | $0.0274 | 4 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 177.0s | 352.0s | 529.0s | 336.3s | 8.89 | $0.0635 | 4 vCPU, 15.6 GB, AMD EPYC |

**docker**: docker build of a small Node app, no layer cache

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 19.0s | 21.0s | 10.0s | 5.9s | $0.0060 | 2 vCPU, 7.7 GB, INTEL(R) XEON(R) PLATINUM 8573C |
| `quietrobot-2cpu` | 0/1, 1 unsupported | 134.0s | – | – | – | – | – | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 0/1, 1 unsupported | 51.0s | – | – | – | – | – | 4 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 0/1, 1 unsupported | 128.0s | – | – | – | – | – | 4 vCPU, 15.6 GB, AMD EPYC |

