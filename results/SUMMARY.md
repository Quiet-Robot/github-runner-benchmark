# All results

1 runs, 4 jobs, 2026-12-27T02:39Z to 2026-12-27T02:39Z, started at 1 different UTC hours (02). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**runson-node**: RunsOn's Node build: opencode, install and type check

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 135.0s | 142.0s | 109.5s | 106.8s | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V74 80-Core Processor |
| `quietrobot-ultra` | 1/1 | 13.0s | 47.0s | 60.0s | 42.0s | 40.5s | $0.0100 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runson-rust**: RunsOn's Rust build: spotify-player, format, test and lint

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 1/1 | 7.0s | 346.0s | 353.0s | 335.1s | 335.1s | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor |
| `quietrobot-ultra` | 1/1 | 13.0s | 105.0s | 118.0s | 100.7s | 100.7s | $0.0197 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

