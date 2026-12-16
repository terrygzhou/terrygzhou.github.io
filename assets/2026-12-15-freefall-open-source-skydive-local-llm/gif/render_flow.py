#!/usr/bin/env python3
"""Freefall loop diagram -> animated data-flow GIF pipeline.

Adapted from the diagram-flow-gif skill template (creative/diagram-flow-gif).
Source: ../freefall-loop.svg (hand-built bright-theme architecture SVG).

Adaptations vs template:
  * viewBox_wh returns (w, h) not (x0+w, y0+h) — this SVG has an offset
    viewBox origin (24,28) and explicit width/height attrs, so the viewport
    must match the element size exactly.
  * edge length threshold 40 -> 30 (pipeline arrows are 38px long).
  * HTML_TEMPLATE braces fixed to single (template uses .replace, not .format)
    and Google Fonts link added so typography matches the static PNG.
"""
import pathlib
import re
import shutil
import subprocess
import json

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "freefall-loop.svg"
OUT = HERE / "freefall-loop-flow.gif"
FRAMES = HERE / ".frames"

# --- timing (seamless loop: TOTAL must be an integer multiple of PERIOD) ---
FPS, PERIOD, TOTAL = 20, 2.5, 5.0
N = int(FPS * TOTAL)
DPR, GIF_W = 1.5, 960

# --- optional overrides (None => auto hue ramp + source-x wave) ---
PHASE = None            # {dstId: 0..1} earlier = departs earlier
COLOR = None            # {dstId: "#hex"}
RECON_DST = set()       # {dstId} -> 1 smaller packet (dotted/recon style)
PUPPETEER_CONF = '{"args":["--no-sandbox","--disable-dev-shm-usage"]}'


def viewBox_wh(svg_text):
    m = re.search(r'viewBox="(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s+([\d.]+)"', svg_text)
    if m:
        x0, y0, w, h = (float(v) for v in m.groups())
        return int(round(w)), int(round(h))
    mw = re.search(r'<svg[^>]*width="([\d.]+)', svg_text)
    mh = re.search(r'<svg[^>]*height="([\d.]+)', svg_text)
    return (int(float(mw.group(1))) if mw else 1200,
            int(float(mh.group(1))) if mh else 800)


def renderer(svg_text):
    if 'data-edge="true"' in svg_text or 'edge-pattern-dashed' in svg_text:
        return "mmdc"
    if re.search(r'stroke-dasharray', svg_text) and re.search(r'<path[^>]*fill="none"', svg_text):
        return "plantuml"
    return "generic"


OVERLAY_JS = r"""
window.__FLOW__ = (function () {
  const P = __PERIOD__;
  const RENDERER = "__RENDERER__";
  const PHASE = __PHASE__;            // {dstId: 0..1}  (optional)
  const COLOR = __COLOR__;            // {dstId: '#hex'} (optional)
  const RECON = new Set(__RECON__);   // {dstId}          (optional)
  const HUES = [152,200,25,330,45,205,280,0,180,120,190,30,300];
  const ns = 'http://www.w3.org/2000/svg';

  function isEdge(el){
    if (!el.getTotalLength || el.getTotalLength() < 30) return false;
    const d = el.getAttribute('d') || '';
    if (d.includes('A0.5,0.5')) return false;            // arrowhead
    if (RENDERER === 'mmdc') return el.hasAttribute('data-edge');
    const fill = el.getAttribute('fill');
    if (fill !== null && fill !== 'none') return false;
    return true;                                          // fill=none connector
  }
  function dashed(el){
    if (RENDERER === 'mmdc') return el.classList.contains('edge-pattern-dashed');
    return !!(el.getAttribute('stroke-dasharray') ||
              /stroke-dasharray/.test(el.getAttribute('style') || ''));
  }
  function idMeta(el){
    let raw = String(el.id || (el.dataset && el.dataset.id) || '');
    let src = null, dst = null;
    if (RENDERER === 'mmdc') {
      raw = raw.replace(/^L_/, '').replace(/_\d+$/, '');
      const u = raw.lastIndexOf('_');
      if (u > 0) { src = raw.slice(0,u).replace(/^my-svg-/,'');
                   dst = raw.slice(u+1).replace(/^my-svg-/,''); }
    } else if (raw.includes('-backto-')) {
      const i = raw.indexOf('-backto-'); src = raw.slice(0,i); dst = raw.slice(i+8);
    } else if (raw.includes('-to-')) {
      const parts = raw.split('-to-'); src = parts[0]; dst = parts[parts.length-1];
    }
    return {src, dst};
  }

  const edges = Array.from(document.querySelectorAll('svg path'))
    .filter(isEdge)
    .map(el => { const m = idMeta(el);
                 return {el, src:m.src, dst:m.dst, dashed:dashed(el),
                         len:el.getTotalLength()}; });

  const xs = edges.map(e => {
    const mm = /M\s*(-?[\d.]+)\s*,/.exec(e.el.getAttribute('d') || '');
    return mm ? parseFloat(mm[1]) : 0;
  });
  const xmin = xs.length ? Math.min(...xs) : 0;
  const rng = (xs.length ? Math.max(...xs) - xmin : 0) || 1;

  const layer = document.createElementNS(ns, 'g');
  layer.setAttribute('id', 'flow-packets');
  document.querySelector('svg').appendChild(layer);
  const pkts = [];
  edges.forEach((e, idx) => {
    let color, phase, count;
    if (COLOR && e.dst && COLOR[e.dst]) {
      color = COLOR[e.dst];
      phase = (PHASE && PHASE[e.dst] != null) ? PHASE[e.dst] : 0;
      count = (e.dashed || RECON.has(e.dst)) ? 1 : 2;
    } else {
      color = 'hsl(' + HUES[idx % HUES.length] + ',80%,45%)';
      phase = (xs[idx] - xmin) / rng;
      count = e.dashed ? 1 : 2;
    }
    const spec = e.dashed ? {r:3.5, o:0.95} : {r:5.5, o:1.0};
    for (let k = 0; k < count; k++) {
      const g = document.createElementNS(ns, 'g');
      const dots = [];
      [[0,1,1],[-0.05,0.62,0.5],[-0.09,0.4,0.25]].forEach(([off,rs,o]) => {
        const c = document.createElementNS(ns, 'circle');
        c.setAttribute('r', spec.r * rs);
        c.setAttribute('fill', color);
        c.setAttribute('stroke', '#fff');
        c.setAttribute('stroke-width', '1.4');
        c.setAttribute('opacity', String(spec.o * o));
        g.appendChild(c); dots.push({c, off});
      });
      layer.appendChild(g);
      pkts.push({el:e.el, dots, len:e.len, phase: k*0.5 + phase});
    }
  });
  function setTime(t){
    pkts.forEach(p => {
      const f = ((t / P + p.phase) % 1 + 1) % 1;
      p.dots.forEach(d => {
        const pos = (((f + d.off) % 1) + 1) % 1;
        const pt = p.el.getPointAtLength(pos * p.len);
        d.c.setAttribute('cx', pt.x);
        d.c.setAttribute('cy', pt.y);
      });
    });
  }
  return {setTime, edges: edges.length, packets: pkts.length};
})();
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>html,body{margin:0;padding:0;background:#f5f5f5;overflow:hidden}</style>
</head><body>__SVG__
<script>__JS__</script>
</body></html>"""


def main():
    FRAMES.mkdir(exist_ok=True)
    svg_text = SRC.read_text()

    W, H = viewBox_wh(svg_text)
    renderer_ = renderer(svg_text)
    print(f"renderer={renderer_}  viewBox={W}x{H}")

    js = (OVERLAY_JS
          .replace("__PERIOD__", str(PERIOD))
          .replace("__RENDERER__", renderer_)
          .replace("__PHASE__", json.dumps(PHASE or {}))
          .replace("__COLOR__", json.dumps(COLOR or {}))
          .replace("__RECON__", json.dumps(list(RECON_DST))))
    html = (HTML_TEMPLATE.replace("__SVG__", svg_text)
            .replace("__JS__", js))
    page_html = FRAMES / "flow.html"; page_html.write_text(html)

    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=DPR)
        pg.goto("file://" + str(page_html), wait_until="load")
        info = pg.evaluate("window.__FLOW__")
        print(f"edges={info['edges']} packets={info['packets']}")
        for i in range(N):
            pg.evaluate(f"window.__FLOW__.setTime({i / FPS:.4f})")
            pg.screenshot(path=str(FRAMES / f"f{i:03d}.png"))
        b.close()

    vf = (f"scale={GIF_W}:-2:flags=lanczos,split[s0][s1];"
          f"[s0]palettegen=max_colors=128[p];"
          f"[s1][p]paletteuse=dither=bayer:bayer_scale=5")
    subprocess.run(["ffmpeg", "-y", "-framerate", str(FPS),
                    "-i", f"{FRAMES}/f%03d.png", "-vf", vf,
                    "-loop", "0", str(OUT)], check=True)
    shutil.rmtree(FRAMES)
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB, {N} frames, {TOTAL}s)")


if __name__ == "__main__":
    main()
