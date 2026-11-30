#!/usr/bin/env bash
# Any byte change to the frozen launch spec → [frozen-source].
set -euo pipefail
printf '\n' >> "$1/docs/launch-spec.md"
