# github-runner-benchmark

The same GitHub Actions jobs, run on three kinds of runner, timed and priced the same way:

- **boat** (`runs-on: boat`, `boat-small`), boat.dev's managed runners.
- **Quiet Robot Sandboxes** (`runs-on: quietrobot-*`), our runners.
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
5 runs, 30 jobs, 2026-12-26T06:23Z to 2026-12-26T06:45Z, started at 1 different UTC hours (06). Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). Method and caveats: README.md.

### All runs so far

**build (cold cache)**: TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `quietrobot-4cpu` | 1/1 | 3.0s | 41.0s | 44.0s | 26.2s | 14.4s | $0.0029 | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 1/1 | 3.0s | 30.0s | 33.0s | 18.8s | 9.2s | $0.0055 | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**build (warm cache)**: TypeScript 5.7.3: same, npm cache restored

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | build step | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 7.0s (5.4–13.8) | 41.0s (40.4–54.2) | 50.0s (45.8–65.2) | 27.4s (23.2–34.7) | 15.8s (14.7–22.3) | – † | 4 vCPU, 15.3/15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V45 96-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6975P-C |
| `quietrobot-4cpu` | 4/4 | 4.0s (3.0–4.0) | 35.5s (30.0–38.0) | 39.0s (34.0–42.0) | 24.8s (20.5–27.5) | 15.2s (14.3–16.2) | $0.0026 ($0.0023–$0.0028) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 4/4 | 8.5s (3.0–15.0) | 23.5s (20.0–27.0) | 32.0s (23.0–42.0) | 15.7s (12.5–18.8) | 9.5s (9.3–9.7) | $0.0053 ($0.0038–$0.0070) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

**runnersbench**: runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)

| Runner | Jobs ok | Wait to start | Job run (GitHub) | Queued to done | Our timed work | Cost per job | Machine seen |
|---|---|---|---|---|---|---|---|
| `ubuntu-latest` | 5/5 | 6.0s (5.4–7.0) | 281.0s (250.0–301.0) | 286.0s (256.0–308.0) | 263.4s (235.0–288.0) | – † | 4 vCPU, 15.6 GB, AMD EPYC 7763 64-Core Processor; AMD EPYC 9V74 80-Core Processor; Intel(R) Xeon(R) 6973P-C; Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz |
| `quietrobot-4cpu` | 5/5 | 3.0s (3.0–4.0) | 156.0s (154.8–183.2) | 160.0s (158.2–186.2) | 147.8s (145.8–174.2) | $0.0107 ($0.0105–$0.0124) | 4 vCPU, 15.6 GB, AMD EPYC |
| `quietrobot-ultra` | 5/5 | 12.0s (3.4–13.0) | 149.0s (115.8–166.6) | 161.0s (122.8–174.2) | 142.5s (110.4–156.3) | $0.0268 ($0.0205–$0.0290) | 4 vCPU, 15.3 GB, AMD EPYC 9R05 |

† `ubuntu-latest` ran on 4 vCPU, 15.3/15.6 GB, not the 2 vCPU / 8 GB priced in prices.json, so no cost is shown for those jobs. That is GitHub's public-repo runner (4 vCPU / 16 GB), free.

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

The `ubuntu-latest` price is for the private-repository 2 vCPU runner. In a public repository,
such as this one, `ubuntu-latest` is GitHub's free 4 vCPU / 16 GB runner, so its cost shows "–"
and its speed is not a like-for-like row against the 2 vCPU sizes.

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
| Docker builds (own workflow, `docker-bench.yml`) | runnersbench's two Docker parts by its own code (`suites/runnersbench/docker.py`): Plausible Analytics built cold with buildx, then rebuilt after a one-file edit on a fresh runner with layers kept in the Actions cache (`type=gha`) | the two parts the `runnersbench` suite leaves out. Start it by pushing to a `docker/**` branch or from Actions; `runners` input picks labels. Results are in the run's summary and artifacts; nothing is committed |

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

  `scripts/summarize.py` counts a job's cost only when the machine it saw (vCPU, and memory within
  10%) is the one its label is priced for in `prices.json`; otherwise the cost shows "–" with a
  footnote. A label with no `prices.json` entry is left out of the tables and named under them.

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
5. **Cold vs warm.** `build` shows cache cold vs warm. The npm cache key is shared across trials
   and runs (it holds the label and `cache_salt`, nothing else), so "cold" is cold only on a
   label's first run, or after `cache_salt` changes; later jobs hit the cache and count as warm.
   A job whose `cache_hit` is unknown (the cache step did not report) counts as cold. Start cold
   vs warm: the first run after an idle hour shows a cold start. The schedule always starts at
   06:17 UTC, so dispatch by hand at other hours for that spread.
6. **Costs are list prices** applied to GitHub's timestamps. Check each provider's billing page
   after a run before using its cost: boat's docs give no rounding rule and say only that starting
   a job is free, and a runner that bills from its machine's start may have started a little before
   GitHub queued the job.
7. **Our pool's runner cap.** The pool that serves this repository starts at most `max_runners`
   sandboxes at once (5 on 2026-12-10). A run with more Quiet Robot jobs than that measures the
   cap, not our start: raise the cap for the benchmark, or send fewer of our jobs per run.
8. **Our side runs in Quiet Robot's own organization**, never a customer or test account.

## Running it

- **By hand**: Actions → Runner benchmark → Run workflow (`benchmark.yml`). Inputs: `runners`, `suites`, `trials`
  (1 to 5), `cache_salt` (change it to force a cold npm cache), `note`, `commit_results`.
- **By push**: edit `run.env` on a `run/**` branch and push. Results are committed to that branch.
- **On a schedule**: set the repository variable `BENCH_SCHEDULE` to `on`; a run starts once a
  day at 06:17 UTC (the default runners, the default suites, 1 trial). Each run costs a few cents on boat and GitHub minutes
  on the org.

A run commits its results to the branch it started from, never to `main`: a run on `main`, the
scheduled ones included, keeps its tables in the run's summary page. Start it from a branch to keep
them. Results land in `results/runs/<UTC time>-<run id>-<attempt>.json`, then `scripts/summarize.py`
rewrites `results/summary.json`, `results/SUMMARY.md`, `results/LATEST.md` and the table above.
Re-run it locally after deleting a bad run file: `python3 scripts/summarize.py --runs results/runs --out results --readme README.md`.

## Setup

- **boat**: the boat CI GitHub App installed on this repository, on a boat plan of $20 a month or
  more (CI is refused on the trial). `boat-small` and `boat` need no other setting.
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
