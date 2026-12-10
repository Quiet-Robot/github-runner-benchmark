#!/usr/bin/env python3
"""Joins one workflow run's bench jobs with what each runner reported and what each job cost.

Sources, per job:
  GitHub Actions API      created_at (queued), started_at (a runner took it), completed_at
  the job's own artifact  meta.json, system.json, steps.jsonl, score.json
  Quiet Robot job history GET /api/v1/github-runners/jobs: billedSec and costUsd, the real bill
                          (only with QR_API_KEY, a key of the internal org that owns the runner pool)
  prices.json             list prices, for GitHub (rounded up to a minute) and boat (per second, start free)

Writes results/runs/<when>-<run id>-<attempt>.json. Standard library only.
"""
import argparse
import datetime as dt
import json
import math
import os
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOB_NAME = re.compile(r"^(?P<runner>\S+) / (?P<suite>[a-z0-9-]+) / (?P<trial>\d+)$")


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def secs(a, b):
    return round((b - a).total_seconds(), 3) if a and b else None


def get_json(url, headers):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def github_jobs(repo, run_id, attempt):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}"}
    jobs, page = [], 1
    while True:
        data = get_json(f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100&page={page}", headers)
        jobs += data.get("jobs", [])
        if len(data.get("jobs", [])) < 100:
            return jobs
        page += 1


def quietrobot_jobs(repo, want_ids):
    """Our job rows for this repo, waiting up to 3 minutes for every wanted job to have its cost."""
    key, base = os.environ.get("QR_API_KEY"), os.environ.get("QR_API_URL", "https://api.quietrobot.ai")
    if not key or not want_ids:
        return {}, ("no QR_API_KEY: costs are list-price estimates" if want_ids else None)
    headers = {"Authorization": f"Bearer {key}", "Accept": "application/json"}
    rows = {}
    for _ in range(18):
        try:
            data = get_json(f"{base}/api/v1/github-runners/jobs?repo={repo}&limit=200", headers)
        except Exception as e:  # the benchmark still reports timings without the bill
            return rows, f"job history unavailable: {type(e).__name__}"
        rows = {}
        for j in data.get("jobs", []):
            # A runner may pick up a different queued job than the one it was started for;
            # ranJobId is the job that actually ran on that sandbox and was billed.
            gid = j.get("ranJobId") or j.get("githubJobId")
            if gid is not None:
                rows[int(gid)] = j
        if all(i in rows and rows[i].get("costUsd") is not None for i in want_ids):
            return rows, None
        time.sleep(10)
    return rows, "some jobs had no cost after 3 minutes"


def read_artifacts(folder):
    found = {}
    for d in Path(folder).glob("bench-*"):
        meta_p = d / "meta.json"
        if not meta_p.exists():
            continue
        meta = json.loads(meta_p.read_text())
        item = {"meta": meta}
        for name in ("system", "score"):
            p = d / f"{name}.json"
            item[name] = json.loads(p.read_text()) if p.exists() else None
        steps = {}
        p = d / "steps.jsonl"
        if p.exists():
            for line in p.read_text().splitlines():
                if line.strip():
                    s = json.loads(line)
                    steps[s["step"]] = {"seconds": s["seconds"], "exit": s["exit"]}
        item["steps"] = steps
        found[meta["job_name"]] = item
    return found


def provider_of(label, prices):
    if label in prices:
        return prices[label]["provider"]
    if label.startswith("quietrobot"):
        return "quietrobot"
    if label.startswith("boat"):
        return "boat"
    return "github"


def cost_of(job, price, qr_row):
    """(usd, billed_seconds, source). None when nothing is known."""
    run_s, wait_s = job["run_s"], job["wait_s"]
    prov = job["provider"]
    if prov == "quietrobot" and qr_row and qr_row.get("costUsd") is not None:
        return qr_row["costUsd"], qr_row.get("billedSec"), "quietrobot job history (billed)"
    if not price or run_s is None:
        return None, None, "no price for this label"
    per_min = price["usd_per_min"]
    if prov == "github":
        billed = math.ceil(run_s / 60) * 60
        return round(billed / 60 * per_min, 6), billed, "github list price, rounded up to a minute"
    if prov == "boat":
        return round(run_s / 60 * per_min, 6), run_s, "boat list price per second, start free (estimate until checked against boat's bill)"
    # Ours without job history: we bill from sandbox start, which is about when the job was queued.
    billed = run_s + (wait_s or 0)
    return round(billed / 60 * per_min, 6), billed, "quietrobot list price estimate (queued to done)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--attempt", default="1")
    ap.add_argument("--event", default="")
    ap.add_argument("--artifacts", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    prices = json.loads((ROOT / "prices.json").read_text())["labels"]
    artifacts = read_artifacts(a.artifacts)
    gh = [j for j in github_jobs(a.repo, a.run_id, a.attempt) if JOB_NAME.match(j["name"])]

    want = [j["id"] for j in gh if provider_of(JOB_NAME.match(j["name"])["runner"], prices) == "quietrobot"]
    qr_rows, qr_note = quietrobot_jobs(a.repo, want)

    jobs = []
    for j in gh:
        m = JOB_NAME.match(j["name"])
        label = m["runner"]
        created, started, completed = ts(j.get("created_at")), ts(j.get("started_at")), ts(j.get("completed_at"))
        art = artifacts.get(j["name"], {})
        meta = art.get("meta") or {}
        # runner_id is 0 or missing when no runner ever took the job (cancelled while queued).
        ran = started is not None and bool(j.get("runner_id")) and bool(j.get("runner_name"))
        job = {
            "github_job_id": j["id"],
            "runner": label,
            "provider": provider_of(label, prices),
            "suite": m["suite"],
            "trial": int(m["trial"]),
            "conclusion": j.get("conclusion"),
            "suite_outcome": meta.get("outcome"),
            "runner_name": j.get("runner_name"),
            "queued_at": j.get("created_at"),
            "started_at": j.get("started_at") if ran else None,
            "completed_at": j.get("completed_at"),
            # Queued to a runner taking the job: the start time a developer waits through.
            "wait_s": secs(created, started) if ran else None,
            # A runner taking the job to the job ending: what GitHub bills.
            "run_s": secs(started, completed) if ran else None,
            # Queued to done: what a developer waits for in all.
            "total_s": secs(created, completed),
            # Runner took the job to our first step: "Set up job", action downloads.
            "setup_s": secs(started, ts(meta.get("first_step_at"))) if ran else None,
            "cache_hit": meta.get("cache_hit"),
            "steps": art.get("steps") or {},
            "score": art.get("score"),
            "system": art.get("system"),
        }
        qr = qr_rows.get(j["id"])
        if qr:
            job["quietrobot"] = {k: qr.get(k) for k in ("id", "cpuClass", "cpus", "memoryMb", "waitSec", "billedSec", "costUsd", "githubUsd", "status")}
        job["cost_usd"], job["billed_s"], job["cost_source"] = cost_of(job, prices.get(label), qr)
        jobs.append(job)

    now = dt.datetime.now(dt.timezone.utc)
    first = min((ts(j["queued_at"]) for j in jobs if j["queued_at"]), default=now)
    run = {
        "run_id": int(a.run_id),
        "attempt": int(a.attempt),
        "event": a.event,
        "note": os.environ.get("NOTE", ""),
        "started_at": first.isoformat().replace("+00:00", "Z"),
        "hour_utc": first.hour,
        "url": f"https://github.com/{a.repo}/actions/runs/{a.run_id}",
        "quietrobot_cost_note": qr_note,
        "jobs": sorted(jobs, key=lambda x: (x["suite"], x["runner"], x["trial"])),
    }
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{first.strftime('%Y-%m-%dT%H%MZ')}-{a.run_id}-{a.attempt}.json"
    path.write_text(json.dumps(run, indent=2) + "\n")
    print(f"{len(jobs)} jobs -> {path}" + (f" ({qr_note})" if qr_note else ""))


if __name__ == "__main__":
    main()
