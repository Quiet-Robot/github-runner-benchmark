# All results

3 runs, 12 jobs, 2026-12-23T18:15Z to 2026-12-23T18:17Z, started at 1 different UTC hours (18). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 3/3 | 7.0s (5.0–23.0) | 8.0s (6.0–13.0) | 13.0s (13.0–36.0) | 0.0s (0.0–0.0) | – † | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-2cpu` | 3/3 | 4.0s (3.0–4.0) | 8.0s (7.0–8.0) | 11.0s (11.0–12.0) | 0.0s (0.0–0.0) | $0.0004 ($0.0004–$0.0004) | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 3/3 | 4.0s (4.0–7.0) | 7.0s (6.0–9.0) | 11.0s (10.0–16.0) | 0.0s (0.0–0.0) | $0.0007 ($0.0007–$0.0011) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 3/3 | 7.0s (6.0–8.0) | 8.0s (7.0–8.0) | 15.0s (14.0–15.0) | 0.0s (0.0–0.0) | $0.0018 ($0.0017–$0.0018) | 4 vCPU, 15.6 GB, AMD EPYC |

† `ubuntu-latest` ran on 4 vCPU, 15.3/15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

