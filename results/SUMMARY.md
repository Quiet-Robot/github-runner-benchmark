# All results

2 runs, 8 jobs, 2026-12-27T02:39Z to 2026-12-27T02:49Z, started at 1 different UTC hours (02). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### Every run so far

**runson-node**: RunsOn's Node build: opencode, install and type check

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 6.0s (5.0–7.0) | 117.0s (99.0–135.0) | 123.0s (104.0–142.0) | 97.1s (84.7–109.5) | 95.1s (83.4–106.8) | – † | 4 vCPU, 15.6 GB, AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor |
| `quietrobot-ultra` | 2/2 | 13.0s (13.0–13.0) | 48.5s (47.0–50.0) | 61.5s (60.0–63.0) | 43.4s (42.0–44.8) | 42.0s (40.5–43.5) | $0.0103 ($0.0100–$0.0105) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runson-rust**: RunsOn's Rust build: spotify-player, format, test and lint

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | timed step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 2/2 | 6.5s (6.0–7.0) | 273.5s (201.0–346.0) | 280.0s (207.0–353.0) | 263.1s (191.0–335.1) | 263.0s (190.9–335.1) | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V74 80-Core Processor |
| `quietrobot-ultra` | 2/2 | 8.0s (3.0–13.0) | 104.0s (103.0–105.0) | 112.0s (106.0–118.0) | 100.0s (99.3–100.7) | 100.0s (99.2–100.7) | $0.0187 ($0.0177–$0.0197) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

