"""Extra study: price of a lower minimum load at 10 bar."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(H/'python'))
import numpy as np, pandas as pd; from model import *
def test_min_load():
    g, m = pd.read_csv(H/'results/gams_min_load.csv'), pd.read_csv(H/'results/matlab_min_load.csv')
    assert np.allclose(g.cost_EUR_kg, m.cost_EUR_kg, atol=1e-4) and np.allclose(g.d_um, m.d_um, atol=.1)
    for r in g.itertuples(): assert np.isclose(optimum(10.0, dict(A, load_min=r.load_min))['cost'], r.cost_EUR_kg, atol=1e-3)
