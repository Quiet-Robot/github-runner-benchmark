# Latest run

[Run 52046542072](https://github.com/Quiet-Robot/github-runner-benchmark/actions/runs/52046542072), 2026-12-27T02:49Z, workflow_dispatch, note: round 3 of 5.

### This run

**runson-node**: RunsOn's Node build: opencode, install and type check

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 5.0s | 99.0s | 104.0s | 84.7s | 83.4s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V45 96-Core Processor |
| `quietrobot-ultra` | 1/1 | 13.0s | 50.0s | 63.0s | 44.8s | 43.5s | $0.0105 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runson-rust**: RunsOn's Rust build: spotify-player, format, test and lint

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 6.0s | 201.0s | 207.0s | 191.0s | 190.9s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-ultra` | 1/1 | 3.0s | 103.0s | 106.0s | 99.3s | 99.2s | $0.0177 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

