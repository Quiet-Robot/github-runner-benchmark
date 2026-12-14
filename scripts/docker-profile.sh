#!/usr/bin/env bash
# Where the time of runnersbench's Plausible image build goes on one runner: which host the VM is on, how long
# each base image takes to pull, and BuildKit's own time for every step of a cold build. Prints to the log and the
# job summary; builds nothing that is kept. Usage: docker-profile.sh <container|docker> (the buildx driver).
set -uo pipefail
DRIVER="${1:-container}"
SHA=8ace1f34f6ebc1d6257ffdc6f9e5a16b6728045c   # the same pinned Plausible release as suites/runnersbench/docker.py
T="${RUNNER_TEMP:-/tmp}"
S="${GITHUB_STEP_SUMMARY:-/dev/null}"
now() { date +%s.%N; }
say() { echo "$*" | tee -a "$S"; }

say "### Docker profile, driver=$DRIVER, label=${BENCH_LABEL:-?}"
say '```'
# Which machine: the VM's outbound address names its host, since our two hosts have different addresses.
say "egress_ip=$(curl -fsS -m 10 https://api.ipify.org 2>/dev/null || echo unknown)"
say "hostname=$(hostname) nproc=$(nproc)"
lscpu | grep -E "Model name|MHz|L3" | tee -a "$S"
say "disk: $(df -h /var/lib/docker /home 2>/dev/null | tr '\n' ';')"
say "mirrors: $(docker info 2>/dev/null | grep -A3 -i 'registry mirrors' | tr '\n' ' ')"
docker version --format 'server={{.Server.Version}}' 2>/dev/null | tee -a "$S"
say '```'

rm -rf "$T/plausible"; mkdir -p "$T/plausible"; cd "$T/plausible"
git init -q && git fetch -q --depth=1 --no-tags https://github.com/plausible/analytics.git "$SHA" && git checkout -q --detach FETCH_HEAD

# Pull time of every base image, one at a time, before the build, so the build's own steps show the compile work.
say '```'
grep -hiE '^FROM ' Dockerfile | awk '{print $2}' | sort -u | while read -r img; do
  case "$img" in scratch|"") continue;; esac
  t0=$(now); docker pull -q "$img" >/dev/null 2>&1; rc=$?; t1=$(now)
  say "pull $img rc=$rc $(printf '%.1f' "$(echo "$t1 - $t0" | bc)")s size=$(docker image inspect "$img" --format '{{.Size}}' 2>/dev/null)"
done
say '```'

if [ "$DRIVER" = docker ]; then docker buildx use default >/dev/null 2>&1 || true; fi
t0=$(now)
docker buildx build --progress=plain --no-cache --output type=cacheonly --provenance=false --sbom=false . >"$T/build.log" 2>&1
rc=$?; t1=$(now)
say "### cold build rc=$rc total $(printf '%.1f' "$(echo "$t1 - $t0" | bc)")s (base images already pulled)"
say '```'
# Each step with its duration: BuildKit prints "#N DONE 12.3s" after the step's own "#N [stage n/m] ..." line.
awk '
  /^#[0-9]+ \[/ { id=$1; $1=""; name[id]=substr($0,2,90) }
  /^#[0-9]+ DONE [0-9.]+s/ { id=$1; d=$3; sub("s","",d); printf "%7.1fs  %s %s\n", d, id, name[id] }
' "$T/build.log" | sort -rn | head -25 | tee -a "$S"
say '```'
[ "$rc" = 0 ] || tail -60 "$T/build.log"
