# All results

1 runs, 32 jobs, 2026-12-14T00:18Z to 2026-12-14T00:18Z, started at 1 different UTC hours (00). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 2.0s (2.0–2.0) | 8.5s (8.0–9.0) | 10.5s (10.0–11.0) | 0.0s (0.0–0.0) | $0.0060 ($0.0060–$0.0060) | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor |
| `quietrobot-2cpu` | 2/2 | 11.0s (11.0–11.0) | 10.5s (10.0–11.0) | 21.5s (21.0–22.0) | 0.0s (0.0–0.0) | $0.0005 ($0.0005–$0.0006) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 2/2 | 35.0s (11.0–59.0) | 9.5s (8.0–11.0) | 44.5s (22.0–67.0) | 0.0s (0.0–0.0) | $0.0022 ($0.0011–$0.0034) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 2/2 | 27.5s (9.0–46.0) | 7.5s (7.0–8.0) | 35.0s (17.0–53.0) | 0.0s (0.0–0.0) | $0.0042 ($0.0020–$0.0064) | 4 vCPU, 15.6 GB, AMD EPYC |

**small-test**: Express 5.1.0: clone, npm ci, npm test

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | test step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 2.0s (2.0–2.0) | 21.0s (19.0–23.0) | 23.0s (21.0–25.0) | 5.3s (4.4–6.1) | 2.6s (2.3–2.9) | $0.0060 ($0.0060–$0.0060) | 4 vCPU, 15.3/15.6 GB, Intel(R) Xeon(R) 6975P-C; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-2cpu` | 2/2 | 12.0s (12.0–12.0) | 28.5s (27.0–30.0) | 40.5s (39.0–42.0) | 8.3s (7.5–9.1) | 3.8s (3.4–4.2) | $0.0010 ($0.0010–$0.0010) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 2/2 | 31.5s (11.0–52.0) | 26.0s (25.0–27.0) | 57.5s (38.0–77.0) | 7.8s (7.5–8.1) | 3.6s (3.5–3.7) | $0.0029 ($0.0019–$0.0039) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 2/2 | 27.0s (9.0–45.0) | 21.5s (21.0–22.0) | 48.5s (31.0–66.0) | 7.5s (7.3–7.8) | 3.7s (3.5–4.0) | $0.0058 ($0.0037–$0.0079) | 4 vCPU, 15.6 GB, AMD EPYC; Intel(R) Xeon(R) Processor @ 2.30GHz |

**v8-tooling**: V8 Web Tooling Benchmark 0.5.3, Node 22.23.1 (higher is better)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | runs/s | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 1.5s (1.0–2.0) | 210.5s (201.0–220.0) | 212.0s (203.0–221.0) | 192.1s (175.9–208.2) | 17.40 (15.14–19.67) | $0.0240 ($0.0240–$0.0240) | 4 vCPU, 15.3/15.6 GB, AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 2/2 | 11.5s (11.0–12.0) | 324.5s (314.0–335.0) | 336.0s (326.0–346.0) | 304.6s (294.6–314.6) | 10.05 (9.70–10.40) | $0.0084 ($0.0081–$0.0086) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 2/2 | 11.5s (11.0–12.0) | 307.5s (301.0–314.0) | 319.0s (313.0–325.0) | 288.4s (281.3–295.5) | 10.09 (9.86–10.32) | $0.0159 ($0.0157–$0.0163) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 2/2 | 26.0s (9.0–43.0) | 288.5s (284.0–293.0) | 314.5s (302.0–327.0) | 273.4s (269.4–277.4) | 10.65 (10.47–10.84) | $0.0377 ($0.0362–$0.0392) | 4 vCPU, 15.6 GB, AMD EPYC |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 2.0s (2.0–2.0) | 294.0s (289.0–299.0) | 296.0s (291.0–301.0) | 273.0s (268.8–277.1) | $0.0300 ($0.0300–$0.0300) | 4 vCPU, 15.3 GB, Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 2/2 | 11.0s (11.0–11.0) | 803.0s (778.0–828.0) | 814.0s (789.0–839.0) | 782.8s (757.5–808.1) | $0.0204 ($0.0197–$0.0210) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 0/2 | 49.0s (47.0–51.0) | – | – | – | – | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 2/2 | 9.0s (9.0–9.0) | 336.5s (327.0–346.0) | 345.5s (336.0–355.0) | 322.8s (312.1–333.5) | $0.0415 ($0.0403–$0.0426) | 4 vCPU, 15.6 GB, AMD EPYC; Intel(R) Xeon(R) Processor @ 2.30GHz |

