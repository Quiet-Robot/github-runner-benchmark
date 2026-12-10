# github-runner-benchmark

The same GitHub Actions jobs, run on three kinds of runner, timed and priced the same way:

- **boat** (`runs-on: boat`, `boat-small`), boat.dev's managed runners.
- **Quiet Robot Sandboxes** (`runs-on: quietrobot-*`), our runners, in the internal org.
- **GitHub-hosted** (`ubuntu-latest`), the baseline.

Early results: read the method notes before quoting a number. Costs other than our own job
history are list-price estimates until checked against each provider's bill.

## Latest numbers

Rewritten by every run from `results/runs/`. Full tables: [results/SUMMARY.md](results/SUMMARY.md),
newest run only: [results/LATEST.md](results/LATEST.md).

<!-- results:start -->
3 runs, 30 jobs, 2026-12-10T04:29Z to 2026-12-10T04:52Z, started at 1 different UTC hours (04). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### All runs so far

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

<!-- results:end -->

## Runners and sizes

Each size pair asks for the same vCPU count and memory where the providers sell it.

**boat is not in the default runs yet.** boat refuses every CI job without its $20 a month plan
("CI on Boat VMs needs the $20/month plan or higher", smoke run 48472277724, 2026-12-10), and we
haven't started one. Its app is installed here, so adding `boat-small,boat` to `runners` is all it
takes once the plan is on.

| Label | Provider | vCPU | Memory | List price / min | Billing |
|---|---|---|---|---|---|
| `ubuntu-latest` | GitHub | 2 | 8 GB (private repo) | $0.006 | rounded up to a whole minute, job start to end |
| `boat-small` | boat | 2 | 4 GB | $0.00175 | per second, sandbox create to delete, start free |
| `quietrobot-2cpu` | Quiet Robot, Standard | 2 | 4 GB | $0.0015 | per second, sandbox start to destroy (boot included) |
| `boat` | boat | 4 | 8 GB | $0.0035 | as above |
| `quietrobot-4cpu` | Quiet Robot, Standard | 4 | 8 GB | $0.003 | as above |
| `quietrobot-performance-4cpu` | Quiet Robot, Performance | 4 | 16 GB | $0.0072 | as above |

Sources and dates are in [prices.json](prices.json). GitHub's 4-core runner needs a larger-runner
setup on the org, so the 4 vCPU tier has no GitHub row unless you add one (any label works in
`runners`). Performance has 16 GB, twice boat's 8: it is there to show what dedicated CPUs buy,
not as the like-for-like row. Like-for-like is `boat-small` vs `quietrobot-2cpu` and `boat` vs
`quietrobot-4cpu`.

## Suites

| Suite | What it runs | What it shows |
|---|---|---|
| `noop` | one `true` | wait to start and the smallest bill a job can have |
| `small-test` | clone Express 5.1.0, `npm ci` from a pinned lockfile, `npm test` (1,234 tests) | a typical small PR check, where start and install dominate |
| `build` | clone TypeScript 5.7.3, `npm ci`, `npx hereby local`, with `~/.npm` in `actions/cache` | a real build; cold cache on a label's first run, warm after |
| `v8-tooling` | V8 Web Tooling Benchmark 0.5.3 on Node 22.23.1, 3 passes | raw CPU, the test StarSling's board reports (geometric mean, runs/s) |
| `docker` | `docker pull node:22-bookworm-slim`, `docker build --no-cache` of a small app | whether Docker works and how fast; "unsupported" where it doesn't |

All code is pinned (tags, lockfiles, Node version), so a difference between rows is the runner.

## What is measured

Per job, from GitHub's API and the job's own timings:

- **Wait to start**: queued (`created_at`) to a runner taking the job (`started_at`). The start a
  developer waits through. For us it includes booting the sandbox, for boat its VM start, for
  GitHub its own pool.
- **Job run**: `started_at` to `completed_at`. What GitHub bills, rounded up.
- **Queued to done**: the whole wait for a developer.
- **Our timed work**: the suite itself, timed inside the job (`scripts/step.sh`), with each step
  (`clone`, `install`, `build`, `test`, each V8 pass) kept separately in `results/runs/`.
- **Machine seen**: `nproc`, memory, CPU model, OS, Docker and `/dev/kvm`, and round trips to
  api.github.com and registry.npmjs.org (`scripts/sysinfo.sh`), so a row is read against what it
  actually ran on.
- **Cost per job**:
  - Quiet Robot: the real bill from our job history (`GET /api/v1/github-runners/jobs`, `costUsd`,
    `billedSec`) when the secret `QR_RUNNERS_API_KEY` is set; else list price from queued to done,
    marked as an estimate.
  - boat: list price per second over the job's run, start free, as boat's docs say. An estimate
    until checked against boat's billing page (see below).
  - GitHub: list price, run time rounded up to a whole minute.

  Each job records which of these it used (`cost_source`).

Tables show the median and the spread: 10th to 90th percentile from 5 jobs up, else lowest to
highest. Failed jobs are counted, not timed.

## Method notes (read before quoting a number)

1. **Same job, same size.** Each suite is the same script on every runner. Compare within a size
   pair. Never put Standard next to boat or GitHub without saying Standard CPUs are shared.
2. **Many runs, many hours.** One run is one sample per runner and suite. Run it at different times
   of day (or turn on the schedule) before quoting a median; the summary lists the UTC hours seen.
3. **Region.** boat runs in Europe only; GitHub picks its own region; our pool runs in US-Virginia.
   Network-heavy steps (clone, install, docker pull) depend on that. CPU-only numbers (`v8-tooling`,
   the `build` step) depend on it least.
4. **Bursts.** All jobs of a run are queued at once. boat's $20 plan allows 12 starts a minute;
   a run with more boat jobs than that measures boat's queue, not its start. The default run has
   10 boat jobs when boat is included. Don't raise `trials` for boat-heavy comparisons; dispatch more runs instead.
5. **Cold vs warm.** `build` shows cache cold vs warm. Start cold vs warm: the first run after an
   idle hour shows a cold start; the scheduled runs give that spread.
6. **Costs are list prices** except our job history. Check boat's billing page after a run before
   using its cost: its docs give no rounding rule and say only that starting a job is free.
7. **Our pool's runner cap.** The pool that serves this repository starts at most `max_runners`
   sandboxes at once (5 on 2026-12-10). A run with more Quiet Robot jobs than that measures the
   cap, not our start: raise the cap for the benchmark, or send fewer of our jobs per run.
8. **Our side runs in the internal org** (Quiet Robot Internal), never a customer or test account.

## Running it

- **By hand**: Actions → Runner benchmark → Run workflow. Inputs: `runners`, `suites`, `trials`
  (1 to 5), `cache_salt` (change it to force a cold npm cache), `note`, `commit_results`.
- **By push**: edit `run.env` on a `run/**` branch and push. Results are committed to that branch.
- **On a schedule**: set the repository variable `BENCH_SCHEDULE` to `on`; a run starts every 6
  hours (the default runners, all suites, 1 trial). Each run costs a few cents on boat and GitHub minutes
  on the org.

Results land in `results/runs/<UTC time>-<run id>-<attempt>.json`, then `scripts/summarize.py`
rewrites `results/summary.json`, `results/SUMMARY.md`, `results/LATEST.md` and the table above.
Re-run it locally after deleting a bad run file: `python3 scripts/summarize.py --runs results/runs --out results --readme README.md`.

## Setup

- **boat**: the boat CI GitHub App installed on this repository, on a boat plan of $20 a month or
  more (CI is refused on the trial). `boat` and `boat-large` need no other setting.
- **Quiet Robot**: the `quiet-robot-runners` app is on every Quiet-Robot repository; the pool is in
  the internal org. For real per-job costs, add the secret `QR_RUNNERS_API_KEY`: an API key of the
  internal org (read scope). Without it costs are list-price estimates.
- **GitHub**: nothing; `ubuntu-latest` minutes bill to the Quiet-Robot org.

## Files

- `.github/workflows/benchmark.yml`: plan → bench matrix → collect and commit.
- `suites/*.sh`: the jobs. `suites/pins/` and `suites/docker/`: the pinned lockfiles and Dockerfile.
- `scripts/step.sh`, `scripts/sysinfo.sh`: timing and machine facts inside a job.
- `scripts/plan.py`, `scripts/collect.py`, `scripts/summarize.py`: the matrix, the join with
  GitHub's API, our job history and prices, and the tables.
- `prices.json`: list prices with their source and the date read.
