# github-runner-benchmark

The same GitHub Actions jobs, run on GitHub's own runners and on others, timed and priced the same
way. We are Quiet Robot, we sell one of them, and this is how we check our own numbers. Everything needed to run it
yourself is here.

- **GitHub-hosted** (`ubuntu-latest`), the baseline.
- **Quiet Robot** (`quietrobot-*`), our runners.
- **Any other service**: add its label. boat's (`boat`, `boat-small`) are already priced.

It reads no API key or secret from any provider: timings come from GitHub's own job data (read
with the workflow's `GITHUB_TOKEN`) and costs from each provider's published price and billing
rule in [prices.json](prices.json).

## Published results

<!-- published -->
| Job | GitHub (`ubuntu-latest`) | Quiet Robot Ultra (`quietrobot-ultra`) |
|---|---|---|
| RunnersBench, four parts: Redis 8 build, PostHog lint and type check, Zod tests | **173 s** (169 to 229) | **80 s** (80 to 80) |
| TypeScript build: `npx hereby local` on TypeScript 5.7.3 | **15.8 s** (14.3 to 25.0) | **9.5 s** (9.2 to 9.7) |
| RunsOn's Node build | **105.0 s** (83.4 to 110.1) | **42.9 s** (40.5 to 44.5) |
| RunsOn's Rust build | **190.9 s** (176.3 to 335.1) | **100.2 s** (99.2 to 100.7) |
| RunnersBench Docker build from scratch | **256.7 s** (192.2 to 274.5) | **104.8 s** (103.9 to 108.9) |
| The same build after a one-file edit | **63.1 s** (47.3 to 65.2) | **28.7 s** (27.0 to 30.4) |

Median of 5 rounds, then the fastest and slowest round. The first two are of December 26, 2026, the rest of December 27. Lower is better. Both runners had 4 vCPU and 16 GB.
<!-- /published -->

Sandboxes with 2 vCPUs and 4 GB, our own runs of public tests ([sandboxes/](sandboxes/README.md)):

| Test | Best run | Place on that test | Newest run, December 27 |
|---|---|---|---|
| AIMultiple, start a sandbox | **0.36 s**, December 25 | 1st of 12 | 0.38 s |
| AIMultiple, resume after an hour | **0.50 s**, December 27 | 3rd of 9 | 0.50 s |
| BoxRouter, single-core performance (7-Zip, one thread) | **8,294 MIPS**, December 24 | level for 1st of 15 | 8,027 MIPS |
| BoxRouter, performance on both vCPUs (7-Zip, two threads) | **17,047 MIPS**, December 27 | 3rd of 15, level with Beam | 17,047 MIPS |

Every round of the builds, with a link to its public log: [December 26](published/2026-12-26/README.md) and [December 27](published/2026-12-27/README.md), with where
our times land among the ones RunsOn and RunnersBench publish. Our first runs of RunsOn's builds and of the sandbox tests, some of
them faster, are in [December 24 and 25](published/2026-12-25/README.md).

## Run it yourself

1. Fork this repository and turn on Actions in the fork.
2. Install the GitHub App of each service you want to test on the fork. GitHub's own runner needs
   nothing. Ours is at [quietrobot.ai/github-runners](https://www.quietrobot.ai/github-runners).
3. Make a branch, so the results have somewhere to go: a run never commits to `main`.
4. Open Actions, then Runner benchmark, then Run workflow. Pick your branch, put the labels in
   `runners` (such as `ubuntu-latest,quietrobot-ultra`) and the jobs in `suites` (such as
   `runnersbench,build`).
5. Read `results/LATEST.md` on that branch when it finishes, or the run's summary page.

Run it a few times at different hours: one run is one sample.

## Numbers from this branch

Rewritten by every run that commits to its branch, from `results/runs/`, together with
`results/SUMMARY.md` (every run) and `results/LATEST.md` (the newest). On `main` it stays empty.

<!-- results:start -->
No runs yet.
<!-- results:end -->

## Runners and sizes

Each size pair asks for the same vCPU count and memory where the providers sell it.

boat is not in the default runs: it needs a paid plan for CI jobs, and we have not published a
measurement of it. Add `boat-small,boat` to `runners` if you have one.

| Label | Provider | vCPU | Memory | List price / min | Billing |
|---|---|---|---|---|---|
| `ubuntu-latest` | GitHub | 2 | 8 GB (private repo) | $0.006 | rounded up to a whole minute, job start to end |
| `boat-small` | boat | 2 | 4 GB | $0.00175 | per second, sandbox create to delete, start free |
| `quietrobot-2cpu` | Quiet Robot, Eco | 2 | 8 GB | $0.002 ($0.0015 on Pro) | per second, sandbox start to destroy (boot included) |
| `boat` | boat | 4 | 8 GB | $0.0035 | as above |
| `quietrobot-4cpu` | Quiet Robot, Eco | 4 | 16 GB | $0.004 ($0.003 on Pro) | as above |
| `quietrobot-performance-4cpu` | Quiet Robot, Performance | 4 | 16 GB | $0.0072 | as above |
| `quietrobot-ultra` | Quiet Robot, Ultra | 4 | 16 GB | $0.010 | as above |

The `ubuntu-latest` price is for the private-repository 2 vCPU runner. In a public repository,
such as this one, `ubuntu-latest` is GitHub's free 4 vCPU / 16 GB runner, so its cost shows "–"
and its speed is not a like-for-like row against the 2 vCPU sizes.

Sources and dates are in [prices.json](prices.json). In a public repository `ubuntu-latest`,
`quietrobot-4cpu` and `quietrobot-ultra` all have 4 vCPU and 16 GB, so their speeds compare like
for like. boat's sizes have half the memory. GitHub's paid 4-core runner needs a larger-runner
setup on an organization; add its label to `runners` to include it.

## Suites

| Suite | What it runs | What it shows |
|---|---|---|
| `noop` | one `true` | wait to start and the smallest bill a job can have |
| `small-test` | clone Express 5.1.0, `npm ci` from a pinned lockfile, `npm test` (1,234 tests) | a typical small PR check, where start and install dominate |
| `build` | clone TypeScript 5.7.3, `npm ci`, `npx hereby local`, with `~/.npm` in `actions/cache` | a real build; cold cache on a label's first run, warm after |
| `v8-tooling` | V8 Web Tooling Benchmark 0.5.3 on Node 22.23.1, 3 passes | raw CPU, the test StarSling's board reports (geometric mean, runs/s) |
| `runnersbench` | [runnersbench.com](https://runnersbench.com)'s job, by its own code (`suites/runnersbench/`, MIT): Redis 8 build, PostHog lint and type check, Zod tests, back to back | a public test you can compare with other services, minus its two Docker builds. Not in the default run: name it in `suites` |
| `runson-node`, `runson-rust` | two of [RunsOn's benchmark](https://runs-on.com/benchmarks/) builds: the same projects, commits and commands, in our own scripts (`suites/runson-*.sh`). Only the steps they time are counted | real builds you can compare with other services. Not in the default run: name them in `suites` |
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
   pair. Eco CPUs are shared, so its times vary more: read its spread, not only its median.
2. **Many runs, many hours.** One run is one sample per runner and suite. Run it at different times
   of day (or turn on the schedule) before quoting a median; the summary lists the UTC hours seen.
3. **Region.** boat runs in Europe; GitHub picks its own region; our jobs run in North America.
   Network-heavy steps (clone, install, docker pull) depend on that. CPU-only numbers (`v8-tooling`,
   the `build` step) depend on it least.
4. **Bursts.** All jobs of a run are queued at once. A provider that limits starts per minute
   then shows its queue, not its start. Don't raise `trials` for those; dispatch more runs instead.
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
7. **Our pool's runner setting.** A pool starts at most `max_runners` jobs at once, a number its
   owner sets. A run with more Quiet Robot jobs than that measures the setting, not our start: raise
   it for the benchmark, or send fewer of our jobs per run.
8. **Our side runs in Quiet Robot's own organization**, on the same runners customers get.
9. **When no Ultra machine is free**, an Ultra job runs on Performance. Check the machine a job saw
   before counting it as Ultra.

## Running it

- **By hand**: Actions → Runner benchmark → Run workflow (`benchmark.yml`). Inputs: `runners`, `suites`, `trials`
  (1 to 5), `cache_salt` (change it to force a cold npm cache), `note`, `commit_results`.
- **By push**: edit `run.env` on a `run/**` branch and push. Results are committed to that branch.
- **On a schedule**: set the repository variable `BENCH_SCHEDULE` to `on`; a run starts once a
  day at 06:17 UTC (the default runners, the default suites, 1 trial). Each run uses paid minutes on every
  provider in it.

A run commits its results to the branch it started from, never to `main`: a run on `main`, the
scheduled ones included, keeps its tables in the run's summary page. Start it from a branch to keep
them. Results land in `results/runs/<UTC time>-<run id>-<attempt>.json`, then `scripts/summarize.py`
rewrites `results/summary.json`, `results/SUMMARY.md`, `results/LATEST.md` and the table above.
Re-run it locally after deleting a bad run file: `python3 scripts/summarize.py --runs results/runs --out results --readme README.md`.

## Setup

- **boat**: the boat CI GitHub App installed on this repository, on a paid boat plan. `boat-small` and `boat` need no other setting.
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
- `sandboxes/`: the same idea for sandboxes: start, resume and CPU, in one script.
- `scripts/step.sh`, `scripts/sysinfo.sh`: timing and machine facts inside a job.
- `scripts/plan.py`, `scripts/collect.py`, `scripts/summarize.py`: the matrix, the join with
  GitHub's API and prices, and the tables.
- `published/`: the results we quote, one folder per date.
- `prices.json`: list prices with their source and the date read.
