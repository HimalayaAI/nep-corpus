# Animated constitutional explainer

An original mathematical explainer made with **Manim Community**, using the
HimalayaAI brand guide's airy white-to-blue gradient, navy and brand-blue palette,
primary logo lockup, evolving diagrams, and counterexamples. It does not
reuse 3Blue1Brown artwork, characters, narration or branding.

The self-contained `output/nepal-constitution-demo.html` embeds the indexed articles, annotations, and reference candidates in one HTML file. It includes an interactive reference map, bilingual source panel, Article 274 simulator, and explicit formalization limits. Generate it with `python3 demo/build_singlefile.py`.

`output/explorer.html` remains the separate video companion with a player and article search; generate it with `python3 demo/build_explorer.py`.

The movie uses the project's real `output/demo-data.json`, produced only after
verification. Source code and narration are included. On-screen mathematical labels are
part of the animation; the final movie has no caption overlays, sidecars, or subtitle stream. Eight chapters explain the structure, source/model distinction, a pending English/Nepali quotation pair, the Article 8 flag citation and its Schedule 2 counterexample, thresholds, a pooling counterexample, negative tests, and the structural training and held-out splits.

## Reproduce

After the Lean/data pipeline passes:

```sh
uv venv .tooling/video-venv
uv pip install --python .tooling/video-venv/bin/python -r demo/requirements.txt
.tooling/video-venv/bin/python demo/render.py --preview
.tooling/video-venv/bin/python demo/render.py
```

The renderer needs FFmpeg, system fonts, and Manim's Cairo/Pango dependencies.
Narration uses Gemini 3.8 Flash TTS with the Kore voice and a restrained
documentary style. Set `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) and run
`python3 demo/synthesize_gemini.py`. The generated chapter WAVs are cached locally
and ignored by Git. The API script is reproducible, but cached voice assets are not
committed. You can supply replacement WAVs named for the eight scene classes. Narration is synthetic, not a human recording.
The render uses Arial for Latin text and Pango fallback for Devanagari. Install
substitutes and adjust `label()` and `equation()` if reproducing on another OS.

Outputs:

- `output/constitution-demo.mp4`: 1920×1080, 30 fps, H.264 video, AAC Gemini narration, no caption overlay or subtitle stream, fast-start playback.
- `output/chapters.json`: actual rendered start time and duration of each chapter.
- `output/demo-contact-sheet.jpg`: visual inspection of the final movie.

The proof count and example counts come from the current verified build. Any
substantive changes to the model require rerunning verification and export before
rendering. Thresholds and source/model caveats in the scenes are hand-authored
explanations and should be updated if the interpretation changes.

The release includes a short social cut at `output/constitution-demo-short.mp4` combining the flag citation challenge and the structural training results. Both release MP4s are tracked so they can be downloaded without local speech credentials.
