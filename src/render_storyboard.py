from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil

ROOT = Path('/home/ubuntu/unit3-lesson1-instructional-design')
OUT = ROOT / 'storyboard_frames'
OUT.mkdir(exist_ok=True)
shutil.copy2(ROOT / 'sample/qa/title-final.png', OUT / 'scene01.png')

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1280,'height':720}, device_scale_factor=1)
    page.goto((ROOT / 'src/scene_engine.html').as_uri(), wait_until='load')
    page.evaluate('document.fonts.ready')
    page.wait_for_timeout(250)
    for scene_id in range(2,11):
        page.evaluate(f'window.renderAt(37,{scene_id},40)')
        page.wait_for_timeout(90)
        page.screenshot(path=str(OUT / f'scene{scene_id:02d}.png'))
    browser.close()
print('Rendered 10 storyboard frames to', OUT)
