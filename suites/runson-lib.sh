# shellcheck shell=bash
# Shared by the two runson-*.sh suites: a fresh work folder, steps timed one by one, and their sum.
: "${BENCH_OUT:?BENCH_OUT must be set}"
work="${RUNNER_TEMP:-/tmp}/runson"
rm -rf "$work"; mkdir -p "$work" "$BENCH_OUT"
timed_total=0

# Times a command or a function in this shell, so what it exports stays. A failure ends the suite.
timed() {
  local name="$1" start end secs; shift
  echo "::group::$name"
  start=$(date +%s.%N)
  "$@"
  end=$(date +%s.%N)
  echo "::endgroup::"
  secs=$(awk -v s="$start" -v e="$end" 'BEGIN { printf "%.3f", e - s }')
  timed_total=$(awk -v a="$timed_total" -v b="$secs" 'BEGIN { printf "%.3f", a + b }')
  printf '{"step":"%s","seconds":%s,"exit":0}\n' "$name" "$secs" >> "$BENCH_OUT/steps.jsonl"
  echo "$name: $secs s"
}

fetch_commit() {
  git init -q "$3"
  git -C "$3" fetch -q --depth=1 --no-tags "$1" "$2"
  git -C "$3" checkout -q --detach FETCH_HEAD
}

finish() {
  printf '{"step":"timed","seconds":%s,"exit":0}\n' "$timed_total" >> "$BENCH_OUT/steps.jsonl"
  echo "::notice title=timed steps::${timed_total} s"
}
