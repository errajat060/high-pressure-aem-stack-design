"""Animation: hydrogen leaking through the membrane while the pressure rises. The dots are an illustration, the curve is calculated."""
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from model import *; from style import *
from pathlib import Path
H = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 11, "legend.fontsize": 9, "lines.linewidth": 2})
def save(fig, draw, frames, fps=15): FuncAnimation(fig, draw, frames=frames, blit=False).save(H/"figures/animation.gif", writer=PillowWriter(fps=fps), dpi=90)
p = np.r_[np.linspace(1, 35, 90), np.full(20, 35.0)]; rng = np.random.default_rng(2); n = 400; y = rng.random(n); x0 = rng.random(n); leak = rng.random(n)
h = 100*hto(.2*1.6, D0, p)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), gridspec_kw=dict(width_ratios=[1.2, 1]))
def draw(f):
    a.clear(); b.clear(); a.axvspan(.45, .55, color='#e8d9b5'); a.grid(False)
    k = int(60 + 150*p[f]/35); a.scatter(.43*x0[:k], (y[:k] + .013*f) % 1, s=16, color=BLUE)
    c = leak < .3*p[f]/35; t = (x0[c] + .02*f) % 1; a.scatter(.45 + .53*t, y[c], s=16, color=RED)
    a.set(xlim=(0, 1), ylim=(0, 1), xticks=[.22, .5, .77], yticks=[], title=f'Hydrogen side at {p[f]:.0f} bar'); a.set_xticklabels(['Hydrogen', 'Membrane', 'Oxygen'])
    b.axhspan(1.5, 7, color='#f7dcd9'); b.axhline(1.5, color=RED, lw=1.5); b.text(17, 1.62, 'Shut-down limit 1.5 %', color=RED, fontsize=10)
    b.plot(p[:f + 1], h[:f + 1], color=BLUE); b.plot(p[f], h[f], 'o', color=BLUE, ms=9)
    b.set(xlim=(0, 36), ylim=(0, 7), xlabel='Pressure, bar', ylabel='Hydrogen in oxygen, %', title='115 µm membrane at 20 % load'); fig.tight_layout()
save(fig, draw, len(p))
