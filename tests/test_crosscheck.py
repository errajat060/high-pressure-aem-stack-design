import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_published_points(): assert np.allclose([voltage(1.6), voltage(2.5)], [1.8, 2.0], atol=1e-9)
def test_crossover_not_fitted():
    x = crossover(1.013 - p_sat(70), D0); assert abs(x/(.2/(4*F) + x) - 0.002) < 3e-4          # 0.2 % measured
def test_matlab():
    for _, r in pd.read_csv(H/'results/matlab_design.csv').iterrows():
        o = optimum(r.p_bar); assert (o is None) == np.isnan(r.cost_EUR_kg)
        if o: assert abs(o['cost'] - r.cost_EUR_kg) < 1e-3
def test_gams():
    g = pd.read_csv(H/'results/gams_design.csv')
    for k in (0, 1, 2): assert abs(optimum(g.p_bar[k])['cost'] - g.cost_EUR_kg[k]) < 1e-4
    assert g.p_bar[3] == 100 and np.isnan(g.cost_EUR_kg[3]) and optimum(100) is None                # no safe cell at 100 bar
