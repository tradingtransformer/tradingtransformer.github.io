#!/usr/bin/env python3
# Builds the Claude Shannon Reddit ad (1080x1350) in two directions as HTML,
# rendered to PNG by Chrome headless (see bottom of file for the command).
#   A "editorial": light paper, one big pull quote, left-aligned.
#   B "signal":    dark, a noisy line resolving into a clean signal.
import math, random

W, H = 1080, 1350

FONTS = """
@font-face { font-family: NY; src: url('file:///System/Library/Fonts/NewYork.ttf'); font-style: normal; font-weight: 100 900; }
@font-face { font-family: NY; src: url('file:///System/Library/Fonts/NewYorkItalic.ttf'); font-style: italic; font-weight: 100 900; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1350px; overflow: hidden; }
body { -webkit-font-smoothing: antialiased; font-feature-settings: 'lnum' 1, 'kern' 1; }
.sans { font-family: -apple-system, 'SF Pro Display', 'Helvetica Neue', sans-serif; }
.serif { font-family: NY, 'New York', Georgia, serif; }
"""

ICON = "charlie-app-icon.jpg"
SOURCE = "Quoted in <i>A Mind at Play</i>, Soni &amp; Goodman, 2017"


def editorial():
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body {{ background: #f2ede3; color: #16130f; position: relative; }}
.wrap {{ position: absolute; inset: 0; padding: 96px 96px 80px; display: flex; flex-direction: column; }}
.label {{ font-size: 24px; font-weight: 600; letter-spacing: 0.22em; color: #8a8174; display: flex; align-items: center; gap: 22px; }}
.label::before {{ content: ''; width: 56px; height: 3px; background: #d4471b; }}
.kicker {{ margin-top: 96px; font-size: 40px; line-height: 1.3; font-style: italic; color: #6d6458; max-width: 860px; text-wrap: balance; }}
.quote {{ margin-top: 36px; font-size: 100px; line-height: 1.02; font-weight: 500; letter-spacing: -0.025em; text-indent: -0.42em; }}
.quote em {{ font-style: italic; color: #d4471b; }}
.cta {{ margin-top: 44px; font-size: 46px; font-weight: 700; letter-spacing: -0.02em; }}
.foot {{ margin-top: auto; border-top: 2px solid #16130f; padding-top: 36px; display: flex; align-items: center; gap: 30px; }}
.icon {{ width: 150px; height: 150px; border-radius: 34px; box-shadow: 0 12px 34px rgba(40,30,10,.2); }}
.brand {{ font-size: 72px; font-weight: 800; letter-spacing: -0.03em; line-height: 1; }}
.by {{ margin-top: 8px; font-size: 34px; font-weight: 600; color: #3d362d; letter-spacing: -0.01em; }}
.store {{ margin-left: auto; align-self: center; font-size: 26px; font-weight: 600; color: #16130f; border: 2px solid #16130f; border-radius: 999px; padding: 14px 26px; white-space: nowrap; }}
.src {{ position: absolute; left: 96px; bottom: 34px; font-size: 19px; color: #a39a8c; }}
</style></head><body><div class="wrap">
  <div class="label sans">CLAUDE SHANNON &middot; 1984</div>
  <div class="kicker serif">He set four goals for AI, from a world-champion chess program to a proof of the Riemann hypothesis. One he called &ldquo;most&nbsp;important&rdquo;:</div>
  <div class="quote serif">&ldquo;A stock-picking program that outperformed the prime rate by <em>50&nbsp;percent.</em>&rdquo;</div>
  <div class="cta sans">We&rsquo;re building it.</div>
  <div class="foot">
    <img class="icon" src="{ICON}">
    <div><div class="brand sans">Charlie</div><div class="by sans">by Trading Transformer</div></div>
    <div class="store sans">On the App Store</div>
  </div>
</div><div class="src sans">{SOURCE}</div></body></html>"""


def signal_path():
    # Left: jagged noise. Right: the same line settling into a clean sine.
    random.seed(7)
    pts = []
    x0, x1, mid = 0, W, 210
    n = 360
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        t = i / n
        clean = math.sin(t * math.pi * 5.0) * 70
        u = min(1.0, t / 0.6)
        noise_amp = 1 - u * u * (3 - 2 * u)  # smoothstep fade-out
        noise = (random.random() - 0.5) * 170 * noise_amp
        y = mid + clean + noise
        pts.append(f"{x:.1f},{y:.1f}")
    return "M" + " L".join(pts)


def signal():
    d = signal_path()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
body {{ background: radial-gradient(120% 80% at 50% 30%, #12141c 0%, #07080b 70%); color: #f4f1ea; position: relative; }}
svg {{ position: absolute; left: 0; top: 100px; }}
.wrap {{ position: absolute; inset: 0; padding: 92px 96px 80px; display: flex; flex-direction: column; }}
.label {{ font-size: 24px; font-weight: 600; letter-spacing: 0.22em; color: #7d8090; }}
.head {{ margin-top: 360px; font-size: 80px; line-height: 1.03; letter-spacing: -0.025em; font-weight: 500; }}
.head em {{ font-style: italic; color: #f2c46d; }}
.body {{ margin-top: 30px; font-size: 32px; line-height: 1.4; color: #a7aab6; max-width: 880px; }}
.body b {{ color: #f4f1ea; font-weight: 600; }}
.cta {{ margin-top: 40px; font-size: 44px; font-weight: 700; letter-spacing: -0.02em; }}
.foot {{ margin-top: auto; border-top: 1px solid #2e313c; padding-top: 32px; display: flex; align-items: center; gap: 30px; }}
.icon {{ width: 132px; height: 132px; border-radius: 30px; }}
.brand {{ font-size: 68px; font-weight: 800; letter-spacing: -0.03em; line-height: 1; }}
.by {{ margin-top: 8px; font-size: 32px; font-weight: 600; color: #c9ccd6; }}
.store {{ margin-left: auto; font-size: 26px; font-weight: 600; color: #f2c46d; border: 2px solid #f2c46d; border-radius: 999px; padding: 14px 26px; white-space: nowrap; }}
.src {{ position: absolute; left: 96px; bottom: 34px; font-size: 19px; color: #555866; }}
</style></head><body>
<svg width="{W}" height="420" viewBox="0 0 {W} 420">
  <defs><linearGradient id="g" x1="0" x2="1">
    <stop offset="0" stop-color="#5b5f6e"/><stop offset="0.5" stop-color="#8f8a7a"/><stop offset="0.75" stop-color="#f2c46d"/><stop offset="1" stop-color="#f2c46d"/>
  </linearGradient></defs>
  <path d="{d}" fill="none" stroke="url(#g)" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>
</svg>
<div class="wrap">
  <div class="label sans">NOISE &rarr; SIGNAL</div>
  <div class="head serif">The father of information theory had one <em>&ldquo;most important&rdquo;</em> goal for&nbsp;AI.</div>
  <div class="body sans">In 1984, Claude Shannon set four goals for AI, from a world&#8209;champion chess program to a proof of the Riemann hypothesis. The most important: <b>a stock-picking program that outperformed the prime rate by 50&nbsp;percent.</b></div>
  <div class="cta sans">We&rsquo;re building it.</div>
  <div class="foot">
    <img class="icon" src="{ICON}">
    <div><div class="brand sans">Charlie</div><div class="by sans">by Trading Transformer</div></div>
    <div class="store sans">On the App Store</div>
  </div>
</div><div class="src sans">{SOURCE}</div></body></html>"""


if __name__ == "__main__":
    for name, fn in (("editorial", editorial), ("signal", signal)):
        with open(f"_shannon-ad-{name}.html", "w") as f:
            f.write(fn())
        print(f"wrote _shannon-ad-{name}.html")
