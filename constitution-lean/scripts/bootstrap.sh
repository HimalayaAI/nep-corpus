#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if ! command -v lake >/dev/null 2>&1 && [ ! -x .tooling/elan/bin/lake ]; then
  mkdir -p .tooling
  curl -fsSL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh -o .tooling/elan-init.sh
  ELAN_HOME="$PWD/.tooling/elan" sh .tooling/elan-init.sh -y --no-modify-path --default-toolchain none
fi
python3 scripts/restore_references.py
python3 scripts/import_source.py --fetch
python3 scripts/import_nepali.py --fetch
python3 scripts/verify.py
python3 scripts/export_corpus.py
