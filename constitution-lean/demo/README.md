# Animated constitutional explainer

An original mathematical explainer made with **Manim Community**, using the
HimalayaAI brand guide's airy white-to-blue gradient, navy and brand-blue palette,
primary logo lockup, evolving diagrams, and counterexamples. It does not
reuse 3Blue1Brown artwork, characters, narration or branding.

The self-contained `output/nepal-constitution-demo.html` embeds the indexed articles, annotations, and reference candidates in one HTML file. It includes an interactive reference map, bilingual source panel, flag opening-geometry summary, and explicit formalization limits. Generate it with `python3 demo/build_singlefile.py`.

`output/explorer.html` remains the separate video companion with a player and article search; generate it with `python3 demo/build_explorer.py`.

The movie uses the project's real `output/demo-data.json`, produced only after
verification. Source code and narration are included. On-screen mathematical labels are
part of the animation; the final movie has no caption overlays, sidecars, or subtitle stream. Eight chapters explain the structure, source/model distinction, a worked Article 84-to-Part 8 structural proof, the Article 8 flag citation and its Schedule 2 counterexample, parliamentary seat composition, the flag's opening geometry, negative tests, and the structural training and held-out splits. It avoids substantive rights, punishment, and amendment-procedure clauses.

The visual sequence takes methodological cues from [Leanvidhan](https://leanvidhan.kuber.studio/): keep an exact source phrase beside its explicit model, animate a concrete change or counterexample through the checker, and distinguish checked propositions from human interpretation. All Nepal scenes and graphics are original. Motion reveals each construction step, fills the two Houses by seat category, rejects an incorrect citation, and grows the training/evaluation split as separate tasks.

## Reproduce

After the Lean/data pipeline passes:

```sh
uv venv .tooling/video-venv
uv pip install --python .tooling/video-venv/bin/python -r demo/requirements.txt
.tooling/video-venv/bin/python demo/render.py --preview
.tooling/video-venv/bin/python demo/render.py
```

The renderer needs FFmpeg, system fonts, and Manim's Cairo/Pango dependencies.
The release narration uses Tarka's `himalaya-tts-115m` model with its `default`
voice. Set `TARKA_API_KEY` (or pass an existing environment file containing it) and
run the synthesis command below. Generated chapter WAVs stay local and are ignored
by Git. Narration is synthetic, not a human recording.

The primary profile uses English narration throughout. An alternative bilingual
profile uses the same model and `default` voice selection for all chapters. English narration switches to
Nepali only for the government Nepali Article 8(2) quotation, then returns to
English. The two quotations are from separate government editions and are not
presented as a certified translation. To synthesize and render this version, pass
an existing environment file that contains `TARKA_API_KEY`:

```sh
python3 demo/synthesize_tarka.py --narration demo/narration.json --audio-dir demo/audio --manifest output/himalaya-tts-en-manifest.json --env-file /path/to/tarka.env
.tooling/video-venv/bin/python demo/render.py --profile himalaya-en
python3 demo/synthesize_tarka.py --env-file /path/to/tarka.env
.tooling/video-venv/bin/python demo/render.py --profile himalaya
```

The Flag Geometry chapter animates Schedule 1's construction from the exact source
instructions. `NepalConstitution/FlagGeometry.lean` proves the normalized base,
perpendicularity, 4/3 height ratio, and first mark length. The animation uses the
government's exact Schedule 1 flag illustration for the emblems. The remaining
construction is explicitly marked as not fully proved by the current Lean model.
The cropped reference image is from the English Constitution PDF, Schedule 1,
printed page 185. Generated Himalaya voice files are local and not committed.
The render uses Arial for Latin text and Pango fallback for Devanagari. Install
substitutes and adjust `label()` and `equation()` if reproducing on another OS.

Outputs:

- `output/constitution-demo.mp4`: 1920×1080, 30 fps, H.264 video, AAC Himalaya English narration, no caption overlay or subtitle stream, fast-start playback.
- `output/constitution-demo-himalaya.mp4`: same visual format, with the Article 8(2) Nepali quote read in the same Himalaya voice amid English narration.
- `output/chapters.json`: actual rendered start time and duration of each chapter.
- `output/demo-contact-sheet.jpg`: visual inspection of the final movie.

The proof count and example counts come from the current verified build. Any
substantive changes to the model require rerunning verification and export before
rendering. Thresholds and source/model caveats in the scenes are hand-authored
explanations and should be updated if the interpretation changes.

The release includes short social cuts at `output/constitution-demo-short.mp4` and `output/constitution-demo-short-himalaya.mp4`, combining the flag construction and citation example, seat counts, the normalized flag ratio, and structural training results. Release MP4s are tracked so they can be downloaded without local speech credentials.
