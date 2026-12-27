#!/usr/bin/env bash
# The Rust build of RunsOn's public benchmark (github.com/runs-on-demo/benchmark-public): spotify-player at the same commit,
# formatted, tested and linted twice. The same versions, commit and commands as theirs, in our own script.
# RunsOn's time is the sum of its timed steps. So is ours: the "timed" line in steps.jsonl.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
# shellcheck source=suites/runson-lib.sh
. "$here/suites/runson-lib.sh"
export CARGO_TERM_COLOR=always CI=true
features="rodio-backend,media-control,image,notify,fzf"

packages() {
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
    build-essential pkg-config libssl-dev libasound2-dev libdbus-1-dev libxcb-shape0-dev libxcb-xfixes0-dev
}

toolchain() {
  command -v rustup >/dev/null || curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain none
  export PATH="$HOME/.cargo/bin:$PATH"
  rustup toolchain install 1.98.1 --profile minimal --component clippy,rustfmt --no-self-update
  export RUSTUP_TOOLCHAIN=1.98.1
  cargo --version
}

timed checkout fetch_commit https://github.com/aome510/spotify-player.git 7dc9d17a7bf5671eb6129fdf9127729f659637fc "$work/src"
timed packages packages
timed toolchain toolchain
cd "$work/src"
timed fmt cargo fmt --all -- --check
timed test cargo test --no-default-features --features "$features"
timed clippy cargo clippy --no-default-features --features "$features" -- -D warnings
timed clippy-no-features cargo clippy --no-default-features -- -D warnings
finish
