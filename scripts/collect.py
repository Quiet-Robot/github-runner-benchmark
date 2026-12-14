#!/usr/bin/env python3
"""Joins one workflow run's bench jobs with what each runner reported and what each job cost.

Sources, per job, all of them public or the workflow's own:
  GitHub Actions API      created_at (queued), started_at (a runner took it), completed_at,
                          read with the workflow's own GITHUB_TOKEN
  the job's own artifact  meta.json, system.json, steps.jsonl, score.json
  prices.json             each label's published price per minute and billing rule

No provider account, API key or secret is read: every cost is the published price applied to
GitHub's own timestamps, so anyone can fork this and get the same numbers for the same jobs.

Writes results/runs/<when>-<run id>-<attempt>.json. Standard library only.
"""
import argparse
import datetime as dt
import json
import math
import os
import re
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


def attempt_of(folder):
    """The run attempt in an artifact folder's name (bench-<job index>-<attempt>); 0 if absent."""
    tail = folder.name.rsplit("-", 1)[-1]
    return int(tail) if tail.isdigit() and folder.name.count("-") >= 2 else 0


def read_artifacts(folder):
    """Artifacts by job name. A re-run job uploads again under a later attempt; the later one wins."""
    found = {}
    for d in sorted(Path(folder).glob("bench-*"), key=attempt_of):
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


def cost_of(job, price):
    """(usd, billed_seconds, source) from the label's published price and billing rule.

    prices.json gives each label:
      bills_from     "started": from a runner taking the job (GitHub, boat: the start is free)
                     "queued":  from the job being queued, the closest public stand-in for a
                                runner that bills from its machine's start (boot included)
      round_up_sec   billed time is rounded up to a multiple of this (60 for GitHub, 1 for per second)
      minimum_sec    smallest billed time, if the provider publishes one (default 0)
    """
    run_s, wait_s = job["run_s"], job["wait_s"]
    if not price or run_s is None:
        return None, None, "no price for this label"
    rule = price.get("bills_from", "started")
    seconds = run_s + (wait_s or 0) if rule == "queued" else run_s
    step = price.get("round_up_sec", 1) or 1
    billed = max(math.ceil(seconds / step) * step, price.get("minimum_sec", 0))
    usd = round(billed / 60 * price["usd_per_min"], 6)
    span = "queued to done" if rule == "queued" else "job start to end"
    unit = "a whole minute" if step == 60 else ("a second" if step == 1 else f"{step} s")
    return usd, billed, f"{price['provider']} list price, {span}, rounded up to {unit}"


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
        job["cost_usd"], job["billed_s"], job["cost_source"] = cost_of(job, prices.get(label))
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
        "jobs": sorted(jobs, key=lambda x: (x["suite"], x["runner"], x["trial"])),
    }
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{first.strftime('%Y-%m-%dT%H%MZ')}-{a.run_id}-{a.attempt}.json"
    path.write_text(json.dumps(run, indent=2) + "\n")
    print(f"{len(jobs)} jobs -> {path}")


if __name__ == "__main__":
    main()
