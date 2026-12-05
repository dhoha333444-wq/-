#!/usr/bin/env python3
"""Render the approved short pilot animation and mux its Arabic narration."""
from pathlib import Path
import json, math, shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / 'sample'
HTML = SAMPLE / 'scene01.html'
AUDIO = SAMPLE / 'narration.wav'
OUT = SAMPLE / 'pilot.mp4'
FRAMES = SAMPLE / 'rendered_frames'
FPS = 24
W, H = 1280, 720


def run(args, **kwargs):
    return subprocess.run(args, check=True, text=True, **kwargs)


def probe_duration(path):
    val = run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(path)], capture_output=True).stdout
    return float(json.loads(val)['format']['duration'])


def main():
    for p in (HTML, AUDIO):
        if not p.exists():
            raise FileNotFoundError(p)
    audio_seconds = probe_duration(AUDIO)
    total_seconds = math.ceil((audio_seconds + 2.25) * FPS) / FPS
    total_frames = round(total_seconds * FPS)
    FRAMES.mkdir(exist_ok=True)
    for old in FRAMES.glob('*.png'):
        old.unlink()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path='/usr/bin/chromium', headless=True,
                                     args=['--no-sandbox','--disable-dev-shm-usage'])
        page = browser.new_page(viewport={'width':W,'height':H}, device_scale_factor=1)
        page.goto(HTML.resolve().as_uri(), wait_until='load')
        page.evaluate('() => document.fonts.ready.then(() => true)')
        page.wait_for_timeout(200)
        for idx in range(total_frames):
            t = idx / FPS
            page.evaluate('(t) => window.renderAt(t)', t)
            page.screenshot(path=str(FRAMES / f'{idx:06d}.png'), type='png')
            if idx % (FPS * 4) == 0:
                print(f'frame {idx}/{total_frames} ({t:.1f}s)', flush=True)
        browser.close()

    silent = SAMPLE / 'pilot-picture.mp4'
    run([
        'ffmpeg','-hide_banner','-loglevel','error','-y','-framerate',str(FPS),
        '-i',str(FRAMES / '%06d.png'),'-c:v','libx264','-preset','veryfast',
        '-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(silent)
    ])
    run([
        'ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(silent),'-i',str(AUDIO),
        '-filter_complex','[1:a]volume=-2dB,apad=pad_dur=2.25,aresample=48000[a]',
        '-map','0:v:0','-map','[a]','-t',f'{total_seconds:.3f}',
        '-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',str(OUT)
    ])
    silent.unlink(missing_ok=True)
    print(f'PILOT={OUT} seconds={total_seconds:.3f} frames={total_frames} audio={audio_seconds:.3f}',flush=True)

if __name__ == '__main__':
    main()
