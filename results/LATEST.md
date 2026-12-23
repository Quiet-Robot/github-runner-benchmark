# Latest run

[Run 51404455933](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/51404455933), 2026-12-23T18:16Z, workflow_dispatch, note: 2026-12-23 e3e6ff0c, empty job round 2.

### This run

**noop**: Empty job: start and the smallest bill

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 5.0s | 8.0s | 13.0s | 0.0s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V45 96-Core Processor |
| `quietrobot-2cpu` | 1/1 | 4.0s | 7.0s | 11.0s | 0.0s | $0.0004 | 2 vCPU, 7.8 GB, AMD EPYC |
| `quietrobot-4cpu` | 1/1 | 7.0s | 9.0s | 16.0s | 0.0s | $0.0011 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-performance-4cpu` | 1/1 | 6.0s | 8.0s | 14.0s | 0.0s | $0.0017 | 4 vCPU, 15.6 GB, AMD EPYC |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

