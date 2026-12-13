# All results

1 runs, 16 jobs, 2026-12-13T16:49Z to 2026-12-13T16:49Z, started at 1 different UTC hours (16). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 9.0s | 11.0s | 0.0s | $0.0060 | 4 vCPU, 15.6 GB, INTEL(R) XEON(R) PLATINUM 8573C |
| `quietrobot-2cpu` | 0/1 | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-4cpu` | 0/1 | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-performance-4cpu` | 0/1 | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

**small-test**: Express 5.1.0: clone, npm ci, npm test

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | test step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 16.0s | 18.0s | 6.5s | 3.1s | $0.0060 | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-2cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-4cpu` | 0/1 | 12.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-performance-4cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 50.0s | 52.0s | 32.8s | 18.1s | $0.0060 | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-2cpu` | 0/1 | 12.0s | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-4cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-performance-4cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

**v8-tooling**: V8 Web Tooling Benchmark 0.5.3, Node 22.23.1 (higher is better)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | runs/s | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 2.0s | 217.0s | 219.0s | 204.0s | 15.87 | $0.0240 | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-2cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-4cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |
| `quietrobot-performance-4cpu` | 0/1 | – | – | – | – | – | – | – (never ran: refused or still queued at cancel) |

