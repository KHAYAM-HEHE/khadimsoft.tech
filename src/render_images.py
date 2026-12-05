#!/usr/bin/env python3
"""Render the PNG icons and social share image with Microsoft Edge (or Chrome) in headless mode.

    python src/render_images.py

Needs: Python 3 with `websockets` (pip install websockets) and Edge or Chrome installed.
Sources: assets/favicon.svg (icons), assets/logo.svg (logo-1024.png), src/images/og.html (og-image.png).
"""
import asyncio, base64, json, os, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import websockets

ROOT = Path(__file__).resolve().parent.parent
BROWSERS = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium"]

# (output file, page html or path, width, height, transparent background)
ICON = '<html><body style="margin:0"><img src="/assets/favicon.svg" style="display:block;width:{s}px;height:{s}px"></body></html>'
JOBS = [(f"assets/{n}", ICON.format(s=s), s, s, True) for n, s in
        [("favicon-32.png", 32), ("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)]]
JOBS += [("assets/logo-1024.png", '<html><body style="margin:0"><img src="/assets/logo.svg" style="display:block;width:1024px"></body></html>', 1024, 520, True),
         ("assets/og-image.png", "/src/images/og.html", 1200, 627, False)]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


async def run():
    browser = next((b for b in BROWSERS if Path(b).exists() or shutil.which(b)), None)
    if not browser:
        sys.exit("Edge or Chrome not found")
    web, dbg = free_port(), free_port()
    server = subprocess.Popen([sys.executable, "-m", "http.server", str(web), "--bind", "127.0.0.1"], cwd=ROOT,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    profile = tempfile.mkdtemp()
    proc = subprocess.Popen([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                             "--disable-sync", f"--remote-debugging-port={dbg}", f"--user-data-dir={profile}", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp = ROOT / "_render_tmp.html"
    try:
        for _ in range(100):
            try:
                req = urllib.request.Request(f"http://127.0.0.1:{dbg}/json/new?about:blank", method="PUT")
                ws_url = json.load(urllib.request.urlopen(req))["webSocketDebuggerUrl"]
                break
            except Exception:
                time.sleep(0.2)
        async with websockets.connect(ws_url, max_size=100_000_000) as ws:
            n = 0

            async def cmd(method, **params):
                nonlocal n
                n += 1
                await ws.send(json.dumps({"id": n, "method": method, "params": params}))
                while True:
                    msg = json.loads(await ws.recv())
                    if msg.get("id") == n:
                        return msg.get("result", msg)

            await cmd("Page.enable")
            await cmd("Emulation.setEmulatedMedia", features=[{"name": "prefers-color-scheme", "value": "light"}])
            for out, src, w, h, transparent in JOBS:
                if src.startswith("/"):
                    url = f"http://127.0.0.1:{web}{src}"
                else:
                    tmp.write_text(src, encoding="utf-8")
                    url = f"http://127.0.0.1:{web}/{tmp.name}"
                await cmd("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=False)
                await cmd("Emulation.setDefaultBackgroundColorOverride",
                          color={"r": 0, "g": 0, "b": 0, "a": 0} if transparent else {"r": 255, "g": 255, "b": 255, "a": 1})
                await cmd("Page.navigate", url=url)
                await asyncio.sleep(1.5)
                await cmd("Runtime.evaluate", expression="document.fonts.ready.then(()=>1)", awaitPromise=True)
                await asyncio.sleep(0.5)
                r = await cmd("Page.captureScreenshot", format="png", clip={"x": 0, "y": 0, "width": w, "height": h, "scale": 1})
                (ROOT / out).write_bytes(base64.b64decode(r["data"]))
                print("wrote", out)
    finally:
        tmp.unlink(missing_ok=True)
        proc.kill()
        server.kill()
        time.sleep(1)
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(run())
