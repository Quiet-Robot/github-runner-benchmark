# Latest run

[Run 51404199271](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51404199271), 2026-12-23T18:15Z, workflow_dispatch, note: 2026-12-23 e3e6ff0c, empty job round 1.

### This run

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 6.0s | 13.0s | 0.0s | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-2cpu` | 1/1 | 4.0s | 8.0s | 12.0s | 0.0s | $0.0004 | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 4.0s | 6.0s | 10.0s | 0.0s | $0.0007 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 8.0s | 7.0s | 15.0s | 0.0s | $0.0018 | 4 vCPU, 15.6 GB, AMD EPYC |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

