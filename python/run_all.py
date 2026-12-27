"""Creates every number and figure of the paper."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from model import *; from style import *
H = Path(__file__).resolve().parent.parent
f = lambda d: d and {k: float(v) for k, v in d.items()}
xc = crossover(1.013 - p_sat(70), D0)
out = dict(r_tot=R_TOT, i0=I0, r_rest=R_REST, sigma=SIGMA, hto_check=float(xc/(.2/(4*F) + xc)))
out['tafel_sensitivity'] = {}
ps = [1.5, 5, 10, 20, 35, 50, 70]
out['designs'] = {str(p): f(optimum(p)) for p in ps}
out['load40'] = {str(p): f(optimum(p, dict(A, load_min=.4))) for p in ps}
out['stacks'] = {p: f(stack(o['i'], o['d_um']/1e4, float(p))) for p, o in out['designs'].items() if o}
out['min_load_115um'] = {str(p): float(min_load(1.6, D0, p)) for p in ps}
out['p_max_115um_20pct'] = float(.2/min_load(1.6, D0, 1.0))
json.dump(out, open(H/'results/results.json', 'w'), indent=1); print(json.dumps(out))
pd.DataFrame([dict(p_bar=p, **o, **out['stacks'][p]) for p, o in out['designs'].items() if o]).to_csv(H/'results/python_design.csv', index=False)
i = np.linspace(.05, 3, 300); fig, ax = plt.subplots()
ax.plot(i, voltage(i), color=BLUE, label='Model, 80 °C'); ax.plot([1.6, 2.5], [1.8, 2.0], 'o', color=ORANGE, ms=8, label='Moreno-González et al. (2023), used for the fit')
ax.set(xlabel='Current density, A/cm²', ylabel='Cell voltage, V'); ax.legend(); fig.tight_layout(); fig.savefig(H/'figures/fig1_voltage.png')
fig, ax = plt.subplots(); p = np.linspace(1, 60, 200)
for d, c in ((50, ORANGE), (115, BLUE), (200, GREEN)): ax.plot(p, 100*min_load(1.6, d/1e4, p), color=c, label=f'{d} µm membrane')
ax.axhline(100, color='k', lw=1, ls='--'); ax.set(xlabel='Hydrogen pressure, bar', ylabel='Lowest safe load, % of 1.6 A/cm²', ylim=(0, 120)); ax.legend(); fig.tight_layout(); fig.savefig(H/'figures/fig2_min_load.png')
fig, ax = plt.subplots()
for k, c, n in (('designs', BLUE, '20 %'), ('load40', ORANGE, '40 %')):
    q = [(float(a), b['cost']) for a, b in out[k].items() if b]; ax.plot(*zip(*q), 'o-', color=c, label=f'Minimum load {n}')
ax.set(xlabel='Hydrogen pressure in the stack, bar', ylabel='Hydrogen cost at 350 bar, EUR/kg'); ax.legend(); fig.tight_layout(); fig.savefig(H/'figures/fig3_cost.png')
