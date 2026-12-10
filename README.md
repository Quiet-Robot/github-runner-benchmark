# github-runner-benchmark

The same GitHub Actions jobs, run on three kinds of runner, timed and priced the same way:

- **boat** (`runs-on: boat`, `boat-small`), boat.dev's managed runners.
- **Quiet Robot Sandboxes** (`runs-on: quietrobot-*`), our runners, in the internal org.
- **GitHub-hosted** (`ubuntu-latest`), the baseline.

It reads no API key or secret from any provider: timings come from GitHub's own job
data (read with the workflow's `GITHUB_TOKEN`) and costs from each provider's published price and
billing rule in [prices.json](prices.json). Fork it, add your own labels, and you get the same
numbers for the same jobs.

Early results: read the method notes before quoting a number. Every cost is a list-price estimate
until checked against the provider's bill.

## Latest numbers

Rewritten by every run from `results/runs/`. Full tables: [results/SUMMARY.md](results/SUMMARY.md),
newest run only: [results/LATEST.md](results/LATEST.md).

<!-- results:start -->
7 runs, 100 jobs, 2026-12-10T08:03Z to 2026-12-10T08:31Z, started at 1 different UTC hours (08). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### All runs so far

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
- **Cost per job**: the label's published price per minute (`usd_per_min` in `prices.json`) times
  its billed time, worked out from GitHub's timestamps by the label's billing rule:
  - `bills_from`: `started` bills from a runner taking the job (GitHub; boat, whose start is free);
    `queued` bills from the job being queued, the nearest public stand-in for a runner billed from
    its machine's start, boot included (Quiet Robot).
  - `round_up_sec`: 60 for GitHub's whole minutes, 1 for per-second billing.
  - `minimum_sec`: the smallest bill, where a provider publishes one.

  Each job records how it was priced (`cost_source`). These are estimates: check a provider's
  billing page after a run before quoting its cost.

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
6. **Costs are list prices** applied to GitHub's timestamps. Check each provider's billing page
   after a run before using its cost: boat's docs give no rounding rule and say only that starting
   a job is free, and a runner that bills from its machine's start may have started a little before
   GitHub queued the job.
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
- **Quiet Robot**: the Quiet Robot runners GitHub App installed on the repository, with a runner
  pool that serves it. No key is needed here.
- **GitHub**: nothing; `ubuntu-latest` minutes bill to the repository's owner.
- **Any other provider**: install its runner app, add its label to `runners` and a line for it in
  `prices.json` with its published price and billing rule.

No secret is read anywhere in the workflow. Pull requests from forks don't start it (it runs only
by hand, on a push to a `run/**` branch, or on the schedule).

## Files

- `.github/workflows/benchmark.yml`: plan → bench matrix → collect and commit.
- `suites/*.sh`: the jobs. `suites/pins/` and `suites/docker/`: the pinned lockfiles and Dockerfile.
- `scripts/step.sh`, `scripts/sysinfo.sh`: timing and machine facts inside a job.
- `scripts/plan.py`, `scripts/collect.py`, `scripts/summarize.py`: the matrix, the join with
  GitHub's API and prices, and the tables.
- `prices.json`: list prices with their source and the date read.
