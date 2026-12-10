# All results

7 runs, 100 jobs, 2026-12-10T08:03Z to 2026-12-10T08:31Z, started at 1 different UTC hours (08). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 10/10 | 2.0s (1.0–166.9) | 8.0s (6.0–8.0) | 10.0s (7.9–174.9) | 0.0s (0.0–0.0) | $0.0060 ($0.0060–$0.0060) | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor; INTEL(R) XEON(R) PLATINUM 8573C; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-2cpu` | 9/10 | 32.0s (26.0–142.2) | 8.0s (7.0–8.2) | 40.0s (33.0–151.0) | 0.0s (0.0–0.0) | $0.0010 ($0.0008–$0.0038) | 2 vCPU, 3.8 GB, ?; AMD EPYC |
| `quietrobot-performance-4cpu` | 9/10 | 20.0s (16.8–161.8) | 8.0s (7.0–9.2) | 27.0s (25.0–168.8) | 0.0s (0.0–0.0) | $0.0032 ($0.0030–$0.0203) | 4 vCPU, 15.6 GB, ?; AMD EPYC |
| `quietrobot-performance-2cpu` | 9/10 | 35.0s (17.0–152.0) | 8.0s (6.8–8.4) | 43.0s (23.8–161.6) | 0.0s (0.0–0.0) | $0.0026 ($0.0014–$0.0097) | 2 vCPU, 7.8 GB, ?; AMD EPYC |

**small-test**: Express 5.1.0: clone, npm ci, npm test

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | test step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 755.0s (137.2–1452.8) | 19.0s (17.8–24.2) | 774.0s (160.2–1472.2) | 5.4s (4.9–6.2) | 2.4s (2.3–2.9) | $0.0060 ($0.0060–$0.0060) | 4 vCPU, 15.3/15.6 GB, AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 5/5 | 935.0s (158.8–1551.8) | 31.0s (28.4–35.2) | 969.0s (192.0–1581.6) | 8.1s (7.9–8.4) | 3.7s (3.6–3.9) | $0.0242 ($0.0048–$0.0395) | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 5/5 | 925.0s (218.2–1561.4) | 22.0s (21.0–24.4) | 947.0s (239.6–1585.4) | 7.3s (6.6–9.5) | 3.3s (3.1–3.4) | $0.1136 ($0.0288–$0.1902) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-2cpu` | 5/5 | 900.0s (212.2–1531.0) | 24.0s (22.2–28.8) | 924.0s (241.0–1553.2) | 8.4s (8.0–10.0) | 3.8s (3.7–4.0) | $0.0554 ($0.0145–$0.0932) | 2 vCPU, 7.8 GB, AMD EPYC |

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 949.0s (214.6–1587.4) | 53.0s (46.2–54.0) | 997.0s (268.0–1637.8) | 32.1s (29.4–37.1) | 17.7s (16.8–22.0) | $0.0060 ($0.0060–$0.0060) | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 5/5 | 976.0s (237.8–1636.0) | 84.0s (78.0–87.6) | 1064.0s (323.0–1715.0) | 54.8s (49.2–56.6) | 29.0s (28.3–30.9) | $0.0266 ($0.0081–$0.0429) | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 5/5 | 998.0s (305.6–1629.8) | 66.0s (66.0–67.0) | 1065.0s (371.6–1696.2) | 46.0s (45.5–47.8) | 24.4s (23.9–25.3) | $0.1278 ($0.0446–$0.2035) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-2cpu` | 5/5 | 970.0s (243.6–1627.4) | 77.0s (72.4–78.8) | 1047.0s (321.8–1699.8) | 53.9s (51.5–55.2) | 30.8s (29.3–32.5) | $0.0628 ($0.0193–$0.1020) | 2 vCPU, 7.8 GB, AMD EPYC |

**v8-tooling**: V8 Web Tooling Benchmark 0.5.3, Node 22.23.1 (higher is better)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | runs/s | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 1003.0s (270.0–1646.2) | 222.0s (206.4–253.8) | 1210.0s (503.6–1888.0) | 209.2s (187.7–241.7) | 14.98 (12.27–17.77) | $0.0240 ($0.0240–$0.0300) | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 5/5 | 1046.0s (315.6–1700.0) | 347.0s (336.0–389.0) | 1378.0s (693.6–2045.0) | 321.8s (312.8–362.7) | 9.96 (8.61–10.37) | $0.0345 ($0.0173–$0.0511) | 2 vCPU, 3.8 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 5/5 | 1065.0s (377.4–1724.8) | 286.0s (269.6–286.6) | 1351.0s (662.6–2000.4) | 269.0s (253.8–271.0) | 11.12 (11.00–11.95) | $0.1621 ($0.0795–$0.2400) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-2cpu` | 5/5 | 1064.0s (337.2–1700.2) | 338.0s (326.4–346.0) | 1388.0s (670.4–2046.2) | 319.5s (310.0–329.8) | 10.04 (9.64–10.32) | $0.0833 ($0.0402–$0.1228) | 2 vCPU, 7.8 GB, AMD EPYC |

