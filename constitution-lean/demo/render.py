#!/usr/bin/env python3
"""Render the narrated Manim explainer with no subtitle overlays."""
import argparse,json,os,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def run(*args,env=None):
    subprocess.run(args,cwd=ROOT,check=True,env=env)

def duration(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)],text=True))

p=argparse.ArgumentParser(); p.add_argument('--preview',action='store_true'); p.add_argument('--audio-only',action='store_true'); p.add_argument('--profile',choices=['himalaya-en','himalaya'],default='himalaya-en'); args=p.parse_args()
bilingual=args.profile=='himalaya'
suffix='-himalaya' if bilingual else ''
chapters_file='narration-himalaya.json' if bilingual else 'narration.json'
chapters=json.loads((ROOT/'demo'/chapters_file).read_text())
audio=ROOT/'demo'/'audio'/'himalaya' if bilingual else ROOT/'demo'/'audio'
audio.mkdir(parents=True,exist_ok=True)
timing={}
for c in chapters:
    wav=audio/(c['scene']+'.wav')
    if not wav.exists():
        script='demo/synthesize_tarka.py'
        raise SystemExit(f'Missing narration WAV: {wav}. Run {script} first or provide chapter WAVs.')
    timing[c['scene']]=duration(wav)
(audio/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
if args.audio_only: raise SystemExit(0)
run('python3','scripts/export_corpus.py')
python=ROOT/'.tooling/video-venv/bin/python'
quality='l' if args.preview else 'h'
manim_env=os.environ.copy()
manim_env['CONSTITUTION_DEMO_AUDIO_DIR']=str(audio)
if bilingual: manim_env['CONSTITUTION_DEMO_BILINGUAL']='1'
else: manim_env.pop('CONSTITUTION_DEMO_BILINGUAL',None)
run(str(python),'-m','manim',f'-q{quality}','--fps','30','--disable_caching','--media_dir','demo/media','demo/scenes.py',*[c['scene'] for c in chapters],env=manim_env)
folder=ROOT/'demo/media/videos/scenes'/('480p30' if args.preview else '1080p30')
files=[folder/(c['scene']+'.mp4') for c in chapters]
concat=ROOT/'demo/concat.txt'; concat.write_text(''.join(f"file '{f}'\n" for f in files))
markers=[]; offset=0
for c,f in zip(chapters,files):
    scene_duration=duration(f)
    markers.append({'scene':c['scene'],'title':c['title'],'start':round(offset,3),'duration':scene_duration})
    offset+=scene_duration
(ROOT/'output'/f'chapters{suffix}.json').write_text(json.dumps(markers,indent=2)+'\n')
preview_suffix='-preview' if args.preview else ''
out=ROOT/'output'/f'constitution-demo{suffix}{preview_suffix}.mp4'
run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat),'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',str(out))
print(f'Rendered {out}: {duration(out):.1f}s')

# A complete short cut for social feeds, using the same chapter audio and frames.
if not args.preview:
    short_scenes = {'FlagWitness', 'TwoHouses', 'FlagRatio', 'StructuralRelease'}
    short_files = [f for c, f in zip(chapters, files) if c['scene'] in short_scenes]
    if len(short_files) != len(short_scenes):
        raise ValueError('Missing social-cut chapter')
    short_list = ROOT/'tmp'/f'social-concat{suffix}.txt'
    short_list.parent.mkdir(exist_ok=True)
    short_list.write_text(''.join(f"file '{f}'\n" for f in short_files))
    run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0',
        '-i',str(short_list),'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac',
        '-b:a','160k','-movflags','+faststart',str(ROOT/'output'/f'constitution-demo-short{suffix}.mp4'))
