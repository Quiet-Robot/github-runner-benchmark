#!/usr/bin/env python3
"""Rolls every results/runs/*.json into results/summary.json, results/SUMMARY.md
(all runs), results/LATEST.md (the newest run) and the table in README.md.

Each job's cost counts only when the machine it saw (vCPU and memory) is the one its label
is priced for in prices.json; otherwise the cell shows "–" with a footnote. Jobs whose label
has no prices.json entry are left out of the tables and listed under them.

Each cell is the median, with the spread in brackets: 10th to 90th percentile
when there are 5 or more jobs, else lowest to highest. Only jobs whose suite
succeeded count toward timings; failures are counted separately.
"""
import argparse
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["ubuntu-latest", "boat-small", "quietrobot-2cpu", "boat", "quietrobot-4cpu", "quietrobot-performance-4cpu", "quietrobot-ultra"]
SUITES = [
    ("noop", "Empty job: start and the smallest bill", None),
    ("small-test", "Express 5.1.0: clone, npm ci, npm test", "test"),
    ("build (cold cache)", "TypeScript 5.7.3: clone, npm ci, hereby local, npm cache missed", "build"),
    ("build (warm cache)", "TypeScript 5.7.3: same, npm cache restored", "build"),
    ("v8-tooling", "V8 Web Tooling Benchmark 0.5.3, Node 22.23.1 (higher is better)", None),
    ("docker", "docker build of a small Node app, no layer cache", "build"),
    ("runnersbench", "runnersbench.com's job without the Docker builds: Redis 8 build, PostHog lint and type check, Zod tests (its own code, run back to back)", None),
    ("runson-node", "RunsOn's Node build: opencode, install and type check", "timed"),
    ("runson-rust", "RunsOn's Rust build: spotify-player, format, test and lint", "timed"),
]
START, END = "<!-- results:start -->", "<!-- results:end -->"


def pct(xs, q):
    xs = sorted(xs)
    k = (len(xs) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def stat(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    lo, hi = (pct(xs, 0.1), pct(xs, 0.9)) if len(xs) >= 5 else (min(xs), max(xs))
    return {"n": len(xs), "median": statistics.median(xs), "lo": lo, "hi": hi}


def fmt(s, unit="s", digits=1):
    if not s:
        return "–"
    f = lambda v: f"{v:.{digits}f}"
    spread = "" if s["n"] == 1 else f" ({f(s['lo'])}–{f(s['hi'])})"
    return f"{f(s['median'])}{unit}{spread}"


def usd(s):
    if not s:
        return "–"
    f = lambda v: f"${v:.4f}"
    return f(s["median"]) + ("" if s["n"] == 1 else f" ({f(s['lo'])}–{f(s['hi'])})")


def machine_matches(system, price):
    """Whether the machine a job saw is the one `price` (a prices.json label entry) is for."""
    if not system or system.get("nproc") != price.get("vcpu"):
        return False
    seen_mb, want_gb = system.get("memory_mb"), price.get("memory_gb")
    if seen_mb is None or want_gb is None:
        return True
    # A VM reports a little less than its nominal memory (3.8 GB seen for 4).
    return abs(seen_mb / 1024 - want_gb) <= 0.1 * want_gb


def unpriced_labels(jobs, prices):
    """Jobs per label that has no entry in `prices`."""
    counts = {}
    for j in jobs:
        if j["runner"] not in prices:
            counts[j["runner"]] = counts.get(j["runner"], 0) + 1
    return counts


def suite_key(j):
    if j["suite"] == "build":
        return "build (warm cache)" if j.get("cache_hit") else "build (cold cache)"
    return j["suite"]


def v8_score(j):
    sc = j.get("score") or {}
    passes = [p for p in sc.get("passes", []) if isinstance(p, (int, float))]
    return statistics.mean(passes) if passes else None


def summarize(jobs, prices):
    groups = {}
    for j in jobs:
        if j["runner"] not in prices:
            continue
        groups.setdefault((suite_key(j), j["runner"]), []).append(j)
    out = {}
    for (suite, runner), js in groups.items():
        ok = [j for j in js if j.get("suite_outcome") == "success" and (j.get("score") or {}).get("status") != "unsupported"]
        unsupported = sum(1 for j in js if (j.get("score") or {}).get("status") == "unsupported")
        priced = [j for j in ok if machine_matches(j.get("system"), prices[runner])]
        main_step = dict((s, m) for s, _, m in SUITES).get(suite)
        row = {
            "jobs": len(js),
            "ok": len(ok),
            "failed": len(js) - len(ok) - unsupported,
            "unsupported": unsupported,
            "wait_s": stat([j["wait_s"] for j in js]),
            "run_s": stat([j["run_s"] for j in ok]),
            "total_s": stat([j["total_s"] for j in ok]),
            "work_s": stat([(j["steps"].get("total") or {}).get("seconds") for j in ok]),
            "main_step_s": stat([(j["steps"].get(main_step) or {}).get("seconds") for j in ok]) if main_step else None,
            "install_s": stat([(j["steps"].get("install") or {}).get("seconds") for j in ok]),
            "cost_usd": stat([j["cost_usd"] for j in priced]),
            "cost_off_machine": len(ok) - len(priced),
            "cost_sources": sorted({j["cost_source"] for j in priced if j.get("cost_source")}),
            "v8_runs_per_s": stat([v8_score(j) for j in ok]) if suite == "v8-tooling" else None,
            "cpu_models": sorted({(j.get("system") or {}).get("cpu_model") or "?" for j in js}),
            "nproc": sorted({(j.get("system") or {}).get("nproc") for j in js if j.get("system")}),
            "memory_gb": sorted({round(((j.get("system") or {}).get("memory_mb") or 0) / 1024, 1) for j in js if j.get("system")}),
        }
        out.setdefault(suite, {})[runner] = row
    return out


def machine_seen(r):
    return f"{'/'.join(map(str, r['nproc']))} vCPU, {'/'.join(map(str, r['memory_gb']))} GB"


def off_machine_notes(summary, prices):
    """One footnote per label with jobs left unpriced because they ran on another machine."""
    notes = {}
    for rows in summary.values():
        for runner, r in rows.items():
            if r["cost_off_machine"] and runner not in notes:
                p = prices[runner]
                note = (f"† `{runner}` ran on {machine_seen(r)}, not the {p['vcpu']} vCPU / {p['memory_gb']} GB "
                        f"priced in prices.json, so no cost is shown for those jobs.")
                if p["provider"] == "github":
                    note += " That is GitHub's public-repo runner (4 vCPU / 16 GB), free."
                notes[runner] = note
    return list(notes.values())


def table(summary, title, prices, unpriced):
    lines = [f"### {title}", ""]
    for suite, desc, main_step in SUITES:
        rows = summary.get(suite)
        if not rows:
            continue
        lines += [f"**{suite}**: {desc}", ""]
        head = ["Runner", "Jobs ok", "Wait to start", "Job run (GitHub)", "Queued to done", "Our timed work"]
        if main_step:
            head.append(f"{main_step} step")
        if suite == "v8-tooling":
            head.append("runs/s")
        head += ["Cost per job", "Machine seen"]
        lines += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
        for runner in sorted(rows, key=lambda r: (ORDER.index(r) if r in ORDER else 99, r)):
            r = rows[runner]
            ok = f"{r['ok']}/{r['jobs']}" + (f", {r['unsupported']} unsupported" if r["unsupported"] else "")
            cells = [f"`{runner}`", ok, fmt(r["wait_s"]), fmt(r["run_s"]), fmt(r["total_s"]), fmt(r["work_s"])]
            if main_step:
                cells.append(fmt(r["main_step_s"]))
            if suite == "v8-tooling":
                cells.append(fmt(r["v8_runs_per_s"], unit="", digits=2))
            machine = (f"{machine_seen(r)}, {'; '.join(r['cpu_models'])}"
                       if r["nproc"] else "– (never ran: refused or still queued at cancel)")
            cells += [usd(r["cost_usd"]) + (" †" if r["cost_off_machine"] else ""), machine]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    lines += [n + "\n" for n in off_machine_notes(summary, prices)]
    if unpriced:
        names = ", ".join(f"`{k}` ({v} jobs)" for k, v in sorted(unpriced.items()))
        lines += [f"Not shown, no entry in prices.json: {names}.", ""]
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--readme")
    ap.add_argument("--prices", default=str(ROOT / "prices.json"))
    a = ap.parse_args()
    files = sorted(Path(a.runs).glob("*.json"))
    runs = [json.loads(p.read_text()) for p in files]
    prices = json.loads(Path(a.prices).read_text())["labels"]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if not runs:
        print("no runs yet")
        return

    all_jobs = [j for r in runs for j in r["jobs"]]
    summary = summarize(all_jobs, prices)
    hours = sorted({r["hour_utc"] for r in runs})
    meta = {
        "runs": len(runs),
        "jobs": len(all_jobs),
        "first": runs[0]["started_at"],
        "last": runs[-1]["started_at"],
        "hours_utc": hours,
    }
    (out / "summary.json").write_text(json.dumps({"meta": meta, "suites": summary}, indent=2) + "\n")

    intro = [
        f"{meta['runs']} runs, {meta['jobs']} jobs, {meta['first'][:16]}Z to {meta['last'][:16]}Z, "
        f"started at {len(hours)} different UTC hours ({', '.join(f'{h:02d}' for h in hours)}). "
        "Median, then (10th–90th percentile) from 5 jobs up, else (lowest–highest). "
        "Method and caveats: README.md.",
        "",
    ]
    all_md = ["# All results", ""] + intro + table(summary, "Every run so far", prices, unpriced_labels(all_jobs, prices))
    (out / "SUMMARY.md").write_text("\n".join(all_md) + "\n")

    last = runs[-1]
    latest = ["# Latest run", "", f"[Run {last['run_id']}]({last['url']}), {last['started_at'][:16]}Z, {last['event']}"
              + (f", note: {last['note']}" if last.get("note") else "") + "."]
    latest.append("")
    latest += table(summarize(last["jobs"], prices), "This run", prices, unpriced_labels(last["jobs"], prices))
    (out / "LATEST.md").write_text("\n".join(latest) + "\n")

    if a.readme:
        p = Path(a.readme)
        text = p.read_text()
        if START in text and END in text:
            head, rest = text.split(START, 1)
            _, tail = rest.split(END, 1)
            body = "\n".join(intro + table(summary, "All runs so far", prices, unpriced_labels(all_jobs, prices)))
            p.write_text(f"{head}{START}\n{body}\n{END}{tail}")
    print(f"{len(runs)} runs, {len(all_jobs)} jobs summarized")


if __name__ == "__main__":
    main()
