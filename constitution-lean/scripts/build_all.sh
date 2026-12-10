#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
# Complete local reproduction: sources, proofs, corpus, explorer, and narrated film.
./scripts/bootstrap.sh
if [ ! -x .tooling/video-venv/bin/python ]; then
  uv venv --python 3.12 .tooling/video-venv
fi
uv pip install --python .tooling/video-venv/bin/python -r demo/requirements.txt
python3 demo/build_explorer.py
if [ ! -f demo/audio/ConstitutionMap.wav ]; then
  python3 demo/synthesize_gemini.py
fi
.tooling/video-venv/bin/python demo/render.py
.tooling/video-venv/bin/python demo/inspect_video.py
