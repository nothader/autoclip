"""Render a StoryForge timeline to MP4.   python -m sf.render stories/<slug>.json [--sheet] [--workers 2]"""
import argparse
import base64
import functools
import http.server
import json
import multiprocessing as mp
import os
import shutil
import socketserver
import subprocess
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARGS = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"]


def _chrome():
    for p in (os.environ.get("SF_CHROME"), "/usr/bin/google-chrome", "/usr/bin/chromium"):
        if p and os.path.exists(p):
            return p


def _serve(port):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)); h.log_message = lambda *a: None
    socketserver.TCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", port), h); threading.Thread(target=s.serve_forever, daemon=True).start(); return s


def _work(args):
    rel, times, fdir, port = args
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        exe = _chrome()
        b = pw.chromium.launch(args=ARGS, executable_path=exe) if exe else pw.chromium.launch(args=ARGS)
        pg = b.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        eng = __import__("json").loads((ROOT / rel).read_text()).get("engine", "index")
        pg.goto(f"http://127.0.0.1:{port}/web/{eng}.html?story=/{rel}")
        try:
            pg.wait_for_function("window.READY === true", timeout=90000)
        except Exception:
            raise RuntimeError("engine failed: " + "; ".join(errs))
        for i, t in times:
            f = Path(fdir) / f"{i:05d}.jpg"
            if not f.exists():
                f.write_bytes(base64.b64decode(pg.evaluate(f"renderFrame({t})").split(",", 1)[1]))
        b.close()


def render(path, sheet=False, workers=2, fps=30, out=None):
    path = Path(path).resolve(); st = json.loads(path.read_text()); slug = st["slug"]; rel = path.relative_to(ROOT).as_posix()
    port = 8800 + os.getpid() % 150; srv = _serve(port); (ROOT / "out").mkdir(exist_ok=True)
    try:
        if sheet:
            fd = Path(f"/tmp/sf_sheet_{slug}"); shutil.rmtree(fd, ignore_errors=True); fd.mkdir()
            T = st["duration"]; times = [(i, round(T * f, 2)) for i, f in enumerate([0.03, 0.12, 0.25, 0.38, 0.5, 0.62, 0.75, 0.88, 0.97])]
            if st.get("shots"):
                times = [(i, round((sh["t0"] + sh["t1"]) / 2, 2)) for i, sh in enumerate(st["shots"])]
            if st.get("thread"):
                th = st["thread"]; times[4] = (4, th["msgs"][-1]["t"] + 0.6)
            _work((rel, times, str(fd), port))
            o = ROOT / "out" / f"{slug}_sheet.jpg"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "1", "-i", str(fd / "%05d.jpg"), "-vf",
                            (f"scale=220:-1,tile={min(len(times), 11)}x{(len(times) + 10) // 11}:padding=6:color=black" if st["height"] > st["width"] else f"scale=400:-1,tile={min(len(times), 6)}x{(len(times) + 5) // 6}:padding=6:color=black"), "-frames:v", "1", str(o)], check=True)
            print(o, [t for _, t in times]); return o
        T = st["duration"]; n = int(round(T * fps)); fd = Path(f"/tmp/sf_frames_{slug}"); fd.mkdir(exist_ok=True)
        allt = [(i, i / fps) for i in range(n)]; c = (n + workers - 1) // workers; t0 = time.time()
        with mp.get_context("spawn").Pool(workers) as p:
            p.map(_work, [(rel, allt[k * c:(k + 1) * c], str(fd), port) for k in range(workers)])
        o = Path(out or ROOT / "out" / f"{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(fd / "%05d.jpg"), "-i", str(path.parent / st["audio"]),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", "-shortest", str(o)], check=True)
        shutil.rmtree(fd, ignore_errors=True)
        print(f"done: {o} ({T:.1f}s, {time.time() - t0:.0f}s)"); return o
    finally:
        srv.shutdown()


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("story"); a.add_argument("--sheet", action="store_true"); a.add_argument("--workers", type=int, default=2)
    a = a.parse_args(); render(a.story, a.sheet, a.workers)
