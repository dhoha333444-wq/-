from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, json, shutil, os

ROOT=Path('/home/ubuntu/unit3-lesson1-instructional-design')
TMP=ROOT/'tmp'; TMP.mkdir(exist_ok=True)
VIDEO=ROOT/'video'; (VIDEO/'scenes').mkdir(parents=True,exist_ok=True)
FPS=24

def run(cmd): subprocess.run(cmd,check=True)
def duration(path):
    out=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)],text=True)
    return float(out.strip())

def encode_mux(picture,audio,out,dur,copy_video=False):
    # Normalize narration gently, pad the final reading hold, and keep all clips stream-compatible.
    vf='fps=24,format=yuv420p'
    cmd=['ffmpeg','-y','-i',str(picture),'-i',str(audio),'-t',f'{dur:.3f}','-map','0:v:0','-map','1:a:0','-vf',vf,
         '-af','loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000,apad=pad_dur=3',
         '-c:v','libx264','-preset','medium','-crf','21','-r','24','-pix_fmt','yuv420p',
         '-c:a','aac','-b:a','160k','-ar','48000','-ac','1','-movflags','+faststart',str(out)]
    run(cmd)

# Scene 1 reuses the approved animated picture, with the same newly generated narration voice as the rest.
pilot=ROOT/'sample/pilot.mp4'; a1=ROOT/'audio/scene01.wav'; d1=duration(pilot)
encode_mux(pilot,a1,VIDEO/'scenes/scene01.mp4',d1)
scene_durations=[d1]

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for sid in range(2,11):
        audio=ROOT/f'audio/scene{sid:02d}.wav'
        d=duration(audio)+1.4
        recdir=TMP/f'record_scene{sid:02d}'; recdir.mkdir(exist_ok=True)
        context=browser.new_context(viewport={'width':1280,'height':720},record_video_dir=str(recdir),record_video_size={'width':1280,'height':720})
        page=context.new_page()
        page.goto((ROOT/'src/scene_engine.html').as_uri(),wait_until='load')
        page.evaluate('document.fonts.ready'); page.wait_for_timeout(150)
        page.evaluate(f'window.playScene({sid},{d})')
        page.wait_for_timeout(int((d+0.25)*1000))
        video=page.video
        page.close(); context.close()
        webm=Path(video.path())
        out=TMP/f'scene{sid:02d}_video.mp4'
        run(['ffmpeg','-y','-i',str(webm),'-an','-vf','fps=24,format=yuv420p','-c:v','libx264','-preset','medium','-crf','21','-r','24','-movflags','+faststart',str(out)])
        encode_mux(out,audio,VIDEO/'scenes'/f'scene{sid:02d}.mp4',d)
        scene_durations.append(d)
        shutil.rmtree(recdir,ignore_errors=True)
        out.unlink(missing_ok=True)
        print(f'Rendered scene {sid:02d}: {d:.2f}s',flush=True)
    browser.close()

# Concatenate compatible H.264/AAC sections.
parts=sorted((VIDEO/'scenes').glob('scene*.mp4'))
concat=TMP/'concat.txt'
concat.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts),encoding='utf-8')
run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(VIDEO/'lesson.mp4')])

# Timeline used by the interactive player: questions pause at the exact end of their scene.
starts=[]; t=0.0
for i,d in enumerate(scene_durations,1):
    starts.append({'scene':i,'start':round(t,3),'end':round(t+d,3),'duration':round(d,3)})
    t+=d
cp_map={3:'concept',4:'steps',8:'implementation'}
checkpoints=[]
for row in starts:
    if row['scene'] in cp_map:
        checkpoints.append({'id':cp_map[row['scene']],'time':row['end'],'rewindTo':row['start'],'scene':row['scene']})
timeline={'fps':FPS,'width':1280,'height':720,'duration':round(t,3),'scenes':starts,'checkpoints':checkpoints}
(ROOT/'assets/timeline.json').write_text(json.dumps(timeline,ensure_ascii=False,indent=2),encoding='utf-8')
print('FINAL',VIDEO/'lesson.mp4',f'{t:.2f}s',flush=True)
