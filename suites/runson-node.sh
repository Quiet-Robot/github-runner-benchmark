#!/usr/bin/env bash
# The Node build of RunsOn's public benchmark (github.com/runs-on-demo/benchmark-public): install Bun, fetch opencode at the
# same commit, install its packages, type-check it. The same versions, commit and commands as theirs, in our own script.
# RunsOn's time is the sum of its timed steps. So is ours: the "timed" line in steps.jsonl. node-gyp is untimed there and here.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
# shellcheck source=suites/runson-lib.sh
. "$here/suites/runson-lib.sh"
export BUN_INSTALL="$work/bun" BUN_INSTALL_CACHE_DIR="$work/bun-cache" OPENCODE_DISABLE_SHARE=true TURBO_TELEMETRY_DISABLED=1 CI=true
export PATH="$BUN_INSTALL/bin:$work/npm/bin:$PATH"

toolchain() {
  mkdir -p "$BUN_INSTALL/bin" "$BUN_INSTALL_CACHE_DIR"
  curl -fsSL -o "$work/bun.zip" https://github.com/oven-sh/bun/releases/download/bun-v1.3.14/bun-linux-x64-baseline.zip
  unzip -q -j "$work/bun.zip" bun-linux-x64-baseline/bun -d "$BUN_INSTALL/bin"
  chmod +x "$BUN_INSTALL/bin/bun"
  bun --version
  node --version
}

timed toolchain toolchain
npm install -g --prefix "$work/npm" node-gyp@12.4.0 >/dev/null
timed clone fetch_commit https://github.com/anomalyco/opencode.git 08fb47373509ba64b13441061314eeacf4264f51 "$work/src"
cd "$work/src"
timed install bun install
git diff --exit-code -- bun.lock package.json
# Four at once, as RunsOn does: turbo's default needs more than 16 GB. No turbo cache, so nothing is replayed.
timed typecheck bun turbo typecheck --concurrency=4 --cache=local:,remote:
finish
