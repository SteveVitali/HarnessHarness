#!/usr/bin/env bash
# check-kit.sh — structural checks of the launch kit in docs/launch/ (R8.29;
# ADR-0487). The logic lives in check-kit.py; the claims trace owns the
# numerals, caveats and lexicon of the same files.
exec python3 "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check-kit.py" "$@"
