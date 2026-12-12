#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if [ -x .tooling/elan/bin/lake ]; then
  export ELAN_HOME="$PWD/.tooling/elan"
  export PATH="$ELAN_HOME/bin:$PATH"
fi
exec lake "$@"
