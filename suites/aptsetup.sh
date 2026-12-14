#!/usr/bin/env bash
# Package setup, as a job does it: refresh apt's lists, then install a handful
# of common build packages. What a runner's reach to its Ubuntu archive costs.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
export DEBIAN_FRONTEND=noninteractive
"$here/scripts/step.sh" apt-update sudo apt-get update -qq
"$here/scripts/step.sh" apt-install sudo apt-get install -y -qq --no-install-recommends \
  libpq-dev libssl-dev libxml2-dev libsqlite3-dev libyaml-dev zlib1g-dev cmake ninja-build
