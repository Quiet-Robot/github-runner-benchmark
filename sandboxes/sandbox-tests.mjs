#!/usr/bin/env node
// Three tests of Quiet Robot sandboxes that public benchmarks also run, so you can repeat our numbers on your
// own account: start, resume after a pause, and 7-Zip on one thread. README.md has how each is measured.
// No dependencies. Reads QR_API_KEY, TESTS (start,resume,cpu), ROUNDS and PAUSE_MINUTES; writes OUT.
import { writeFileSync } from "node:fs";

const BASE = "https://api.quietrobot.ai/api/v1";
const KEY = process.env.QR_API_KEY;
if (!KEY) throw new Error("Set QR_API_KEY to a key of your own organization");
const TESTS = (process.env.TESTS ?? "start,resume,cpu").split(",");
const ROUNDS = Number(process.env.ROUNDS ?? 5);
const PAUSE_MINUTES = Number(process.env.PAUSE_MINUTES ?? 60);
const STARTS_A_ROUND = 20;
const RESUMES = 20;
const CPU_SANDBOXES_A_ROUND = 4;
const BETWEEN_ROUNDS_MS = 60_000;
const SIZE = { cpus: 2, memoryMb: 4096 };

const SEVEN_ZIP = "https://github.com/boxrouter/bench-assets/releases/download/tools-v1/7zzs-25.01-linux-x64-static";
const SEVEN_ZIP_SHA256 = "5ef56fbef44a9b618036a90039d4a709a18e0950d7939112114f5c43674c5422";

const live = new Set();
const rows = [];
const sleep = (ms) => new Promise((done) => setTimeout(done, ms));
const secondsSince = (t0) => (performance.now() - t0) / 1000;

async function api(method, path, body) {
  const res = await fetch(BASE + path, {
    method,
    headers: { Authorization: `Bearer ${KEY}`, "Content-Type": "application/json" },
    body: body && JSON.stringify(body),
    signal: AbortSignal.timeout(180_000),
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`${method} ${path}: ${res.status} ${text.slice(0, 300)}`);
  return text ? JSON.parse(text) : null;
}

async function create(options = {}) {
  const info = await api("POST", "/sandboxes", { template: "base", ...SIZE, timeoutSec: 1200, ...options });
  live.add(info.id);
  if (info.status !== "running") throw new Error(`created in status ${info.status}`);
  return info;
}

async function destroy(id) {
  await api("DELETE", `/sandboxes/${id}`);
  live.delete(id);
}

/** One command, waited for to its end. */
async function run(id, cmd) {
  let e = await api("POST", `/sandboxes/${id}/exec`, { cmd, timeoutMs: 120_000 });
  while (e.status === "running") {
    await sleep(100);
    e = await api("GET", `/executions/${e.id}`);
  }
  if (e.exitCode !== 0) throw new Error(`exit ${e.exitCode}: ${(e.stderr ?? "").slice(-300)}`);
  return e.stdout ?? "";
}

/** Keeps every try, failed ones included. */
async function measure(test, round, task) {
  const row = { test, round, at: new Date().toISOString() };
  try {
    Object.assign(row, { ok: true }, await task());
  } catch (error) {
    Object.assign(row, { ok: false, error: error.message.slice(0, 300) });
  }
  rows.push(row);
  console.log(JSON.stringify(row));
}

/** From asking for a sandbox to the answer of its first command. */
async function start() {
  const t0 = performance.now();
  const { id, cpuClass } = await create();
  try {
    await run(id, "echo ok");
    return { seconds: secondsSince(t0), cpuClass };
  } finally {
    await destroy(id);
  }
}

// A shell holds a random value in memory and counts. On USR1 it writes both down.
const HOLD = `value=$(head -c 16 /dev/urandom | base64); echo "$value" > /tmp/value; n=0
trap 'echo "$value $n" > /tmp/state' USR1
while :; do n=$((n+1)); echo $n > /tmp/count; sleep 1; done`;

/** From asking to resume to the answer of the next command. The program must still be running, its memory intact. */
async function resume() {
  const { id, cpuClass } = await create({ timeoutSec: 3600 });
  try {
    await run(id, `cat > /tmp/hold.sh <<'EOS'\n${HOLD}\nEOS\nnohup bash /tmp/hold.sh >/dev/null 2>&1 & echo $! > /tmp/hold.pid`);
    await sleep(3000);
    const before = Number(await run(id, "cat /tmp/count"));
    await api("POST", `/sandboxes/${id}/pause`);
    await sleep(PAUSE_MINUTES * 60_000);
    const t0 = performance.now();
    await api("POST", `/sandboxes/${id}/resume`);
    await run(id, "echo ok");
    const seconds = secondsSince(t0);
    const state = await run(id, `kill -USR1 $(cat /tmp/hold.pid) && sleep 2 && [ "$(cut -d' ' -f1 /tmp/state)" = "$(cat /tmp/value)" ] && cut -d' ' -f2 /tmp/state`);
    if (!(Number(state) >= before)) throw new Error(`the counter went from ${before} to ${state.trim()}`);
    return { seconds, cpuClass, pauseMinutes: PAUSE_MINUTES };
  } finally {
    await destroy(id);
  }
}

/** 7-Zip's own benchmark: the total rating, in MIPS, on one thread and on both. */
async function cpu() {
  const { id, cpuClass } = await create({ cpuClass: "performance" });
  try {
    await run(id, `curl -fsSL ${SEVEN_ZIP} -o /tmp/7zzs && echo '${SEVEN_ZIP_SHA256}  /tmp/7zzs' | sha256sum -c - && chmod +x /tmp/7zzs`);
    const rating = async (threads) => Number((await run(id, `/tmp/7zzs b -mmt${threads}`)).match(/^Tot:.*\s(\d+)\s*$/m)[1]);
    return { oneThread: await rating(1), twoThreads: await rating(2), cpuClass };
  } finally {
    await destroy(id);
  }
}

async function startRound(round) {
  for (let i = 0; i < STARTS_A_ROUND; i++) {
    await measure("start", round, start);
    await sleep(2000);
  }
}

async function cpuRound(round) {
  for (let i = 0; i < CPU_SANDBOXES_A_ROUND; i++) await measure("cpu", round, cpu);
}

/** All paused at the same time, begun five seconds apart so no two resume together. */
async function resumeAll() {
  const lane = async (i) => {
    await sleep(i * 5000);
    await measure("resume", 1, resume);
  };
  await Promise.all(Array.from({ length: RESUMES }, (_, i) => lane(i)));
}

async function rounds() {
  for (let round = 1; round <= ROUNDS; round++) {
    if (TESTS.includes("start")) await startRound(round);
    if (TESTS.includes("cpu")) await cpuRound(round);
    await sleep(BETWEEN_ROUNDS_MS);
  }
}

function median(values) {
  const s = values.toSorted((a, b) => a - b);
  return (s[Math.floor((s.length - 1) / 2)] + s[Math.ceil((s.length - 1) / 2)]) / 2;
}

function summary() {
  const of = (test, field) => rows.filter((r) => r.test === test && r.ok).map((r) => r[field]);
  const line = (name, values) => values.length && { name, median: median(values), low: Math.min(...values), high: Math.max(...values), count: values.length };
  return [
    line("start, seconds", of("start", "seconds")),
    line(`resume after ${PAUSE_MINUTES} minutes, seconds`, of("resume", "seconds")),
    line("7-Zip on one thread, MIPS", of("cpu", "oneThread")),
    line("7-Zip on two threads, MIPS", of("cpu", "twoThreads")),
  ].filter(Boolean);
}

try {
  await rounds();
  if (TESTS.includes("resume")) await resumeAll();
} finally {
  await Promise.allSettled([...live].map(destroy));
  const failed = rows.filter((r) => !r.ok).length;
  console.table(summary());
  console.log(`failed: ${failed} of ${rows.length}`);
  writeFileSync(process.env.OUT ?? "sandbox-tests.json", JSON.stringify({ size: SIZE, summary: summary(), failed, rows }, null, 1));
  if (failed) process.exitCode = 1;
}
