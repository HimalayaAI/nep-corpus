#!/usr/bin/env python3
"""Check final media streams and extract reproducible visual inspection artifacts."""
import argparse, json, subprocess
from fractions import Fraction
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('--profile',choices=['himalaya-en','himalaya'],default='himalaya-en'); args=p.parse_args()
suffix='-himalaya' if args.profile=='himalaya' else ''
movie=ROOT/'output'/f'constitution-demo{suffix}.mp4'
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
v=next(s for s in meta['streams'] if s['codec_type']=='video')
a=next(s for s in meta['streams'] if s['codec_type']=='audio')
assert (v['width'],v['height'])==(1920,1080)
assert v['codec_name']=='h264' and v['r_frame_rate']=='30/1'
assert abs(float(Fraction(v['avg_frame_rate']))-30)<.01
assert a['codec_name']=='aac'
assert not any(s['codec_type']=='subtitle' for s in meta['streams'])
chapters=json.loads((ROOT/'output'/f'chapters{suffix}.json').read_text())
assert abs(float(meta['format']['duration'])-sum(c['duration'] for c in chapters))<1
# Decode the full file; corrupt packets or timestamps must fail the check.
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-i',str(movie),'-f','null','-'],check=True)
tmp=ROOT/'tmp/video-check';tmp.mkdir(parents=True,exist_ok=True)
frames=[]
for i,c in enumerate(chapters):
    out=tmp/f'{i+1}.jpg'
    sample_at=min(45 if c['scene']=='FlagWitness' else 13,c['duration']-2)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(c['start']+sample_at),'-i',str(movie),'-frames:v','1',str(out)],check=True)
    frames.append(Image.open(out).convert('RGB'))
poster=frames[0];poster.save(ROOT/'output'/f'demo-poster{suffix}.jpg',quality=93)
w,h=640,360
sheet=Image.new('RGB',(w*2,(h+40)*4),(239,249,253))
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',19)
for i,(im,c) in enumerate(zip(frames,chapters)):
    x=(i%2)*w;y=(i//2)*(h+40)
    sheet.paste(im.resize((w,h)),(x,y))
    draw.text((x+15,y+h+10),f'{i+1:02d}  {c["title"]}',font=font,fill='#405873')
sheet.save(ROOT/'output'/f'demo-contact-sheet{suffix}.jpg',quality=93)
report={'duration_seconds':float(meta['format']['duration']),'width':v['width'],'height':v['height'],
        'fps':v['r_frame_rate'],'average_fps':float(Fraction(v['avg_frame_rate'])),'video_codec':v['codec_name'],'audio_codec':a['codec_name'],
        'subtitle_streams':0,'chapters':len(chapters),
        'full_decode':'passed','narration':'Tarka Himalaya TTS, himalaya-tts-115m, default voice',
        'branding':'HimalayaAI primary lockup; white-to-blue gradient; navy and brand-blue palette',
        'visual_review_artifact':'demo-contact-sheet.jpg'}
(ROOT/'output'/f'video-verification{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
