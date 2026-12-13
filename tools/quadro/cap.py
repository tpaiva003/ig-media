import sys, pathlib
from playwright.sync_api import sync_playwright
html, out = sys.argv[1], pathlib.Path(sys.argv[2]); FPS=30
out.mkdir(exist_ok=True); [f.unlink() for f in out.glob('*.jpg')]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file://'+str(pathlib.Path(html).resolve())); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
    total=pg.evaluate("setT(0)"); print('total',round(total,2))
    ts=[float(x) for x in sys.argv[3:]] or [i/FPS for i in range(int(total*FPS))]
    for k,t in enumerate(ts):
        pg.evaluate(f"setT({t})"); pg.screenshot(path=str(out/f"f{k:05d}.jpg"),type='jpeg',quality=88)
    b.close()
