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
1 runs, 32 jobs, 2026-12-14T00:18Z to 2026-12-14T00:18Z, started at 1 different UTC hours (00). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### All runs so far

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
| `runnersbench` | [runnersbench.com](https://runnersbench.com)'s job, by its own code (`suites/runnersbench/`, MIT): Redis 8 build, PostHog lint and type check, Zod tests, back to back | where we would sit on that board, minus its two Docker builds. Not in the default run: name it in `suites` |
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
