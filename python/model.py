"""Design of a high-pressure AEM electrolysis cell and stack.

Calibration: Moreno-Gonzalez et al. (2023), doi:10.1016/j.powera.2023.100109
  1.8 V at 1.6 A/cm2 and 2.0 V at 2.5 A/cm2 (80 C, 1 M KOH), HFR 0.103 ohm cm2, wet membrane 115 um,
  H2 permeability 1.65e-16 mol/(s cm Pa) at 60 C, shut-down when H2 in O2 is about 1.5 %.
Check (not used for the fit): 0.2 % H2 in O2 at 0.2 A/cm2 and 70 C in the same paper.
"""
import numpy as np
from scipy.optimize import minimize

F, R, M = 96485.33, 8.314462, 2.01588e-3
B = 0.10                                   # V/decade, both electrodes together (assumed)
D0, HFR, PERM = 0.0115, 0.103, 1.65e-16    # cm, ohm cm2, mol/(s cm Pa)
SIGMA = D0/HFR                             # S/cm, all HFR given to the membrane
A = dict(t=80.0, p_del=350.0, price=0.0893, area_cost=5000.0, crf=0.0858 + 0.04, flh=5000.0,
         load_min=0.2, hto_max=0.015, eta_c=0.55, eta_rect=0.95)
# delivery bar, EUR/kWh, EUR per m2 cell area (assumed), annuity + O&M, h/a, minimum load, H2 in O2 limit

def p_sat(t): return 10**(8.07131 - 1730.63/(233.426 + t))*1.333224e-3
def u_rev(t, p_h2=1.0):
    k = t + 273.15
    return 1.5184 - 1.5421e-3*k + 9.523e-5*k*np.log(k) + 9.84e-8*k**2 + R*k/(2*F)*np.log(p_h2)

def fit():
    """Total ohmic resistance and exchange current density from the two published points."""
    r = (2.0 - 1.8 - B*np.log10(2.5/1.6))/(2.5 - 1.6)
    return r, 1.6/10**((1.8 - u_rev(80.0) - r*1.6)/B)
R_TOT, I0 = fit()
R_REST = R_TOT - HFR

def voltage(i, d=D0, p=1.0, t=80.0): return u_rev(t, p) + B*np.log10(i/I0) + (R_REST + d/SIGMA)*i
def crossover(p, d): return PERM*p*1e5/d                          # mol/(s cm2)
def hto(i, d, p):
    x = crossover(p, d); return x/(i/(4*F) + x)
def eta_f(i, d, p): return 1 - 2*F*crossover(p, d)/i

def w_comp(p, a=A, stages=3):
    g = 1.405; k = 298.15
    return stages*g/(g - 1)*R*k*((a['p_del']/p)**((g - 1)/(g*stages)) - 1)/M/3.6e6/a['eta_c']

def cell(i, d, p, a=A):
    u, e = voltage(i, d, p, a['t']), eta_f(i, d, p)
    m = e*i*1e4/(2*F)*M*3600                                       # kg/(h m2)
    sec_el = i*1e4*u/a['eta_rect']/1e3/m
    sec = sec_el + w_comp(p, a)
    return dict(u=u, eta_f=e, m=m, sec_el=sec_el, w_c=w_comp(p, a), sec=sec, hto_min=hto(a['load_min']*i, d, p),
                cost=a['price']*sec + a['area_cost']*a['crf']/(m*a['flh']))

def optimum(p=None, a=A):
    """Cheapest current density, membrane thickness and pressure (or fixed pressure)."""
    best = None
    pb = (1.5, 100) if p is None else (p, p)
    for s in [(1.0, .8, .3), (2.0, 1.5, .6), (3.6, 2.9, .6)]:
        x0 = [s[0], s[1], np.log10(np.sqrt(pb[0]*pb[1])) if p is None else np.log10(p)]
        r = minimize(lambda x: cell(x[0], x[1]/100, 10**x[2], a)['cost'], x0, method='SLSQP', options=dict(ftol=1e-12, maxiter=500),
                     bounds=[(.2, 4), (.3, 3), tuple(np.log10(pb))],
                     constraints=dict(type='ineq', fun=lambda x: 100*(a['hto_max'] - cell(x[0], x[1]/100, 10**x[2], a)['hto_min'])))
        if r.success and (best is None or r.fun < best.fun): best = r
    if best is None: return None                                  # no membrane up to 300 um meets the gas purity limit
    x = best.x; return dict(i=x[0], d_um=x[1]*100, p=10**x[2], **cell(x[0], x[1]/100, 10**x[2], a))

def stack(i, d, p, m_target=2.0, area=500.0, rods=12, a=A):
    """Cell count and clamping of a round stack. area cm2, m_target kg/h."""
    c = cell(i, d, p, a); n = int(np.ceil(m_target/(c['m']*area/1e4)))
    r_seal = np.sqrt(area/np.pi)*10 + 15                           # mm, seal 15 mm outside the active area
    force = (p*0.1*1.5)*np.pi*r_seal**2 + 2*np.pi*r_seal*150       # N, 1.5 x pressure + 150 N/mm seal line load (assumed)
    per_rod = force/rods; area_rod = per_rod/(0.7*640)             # mm2, 8.8 rods loaded to 70 % of yield
    r_bolt = r_seal + 30
    t_plate = np.sqrt(3*(3 + 0.3)*(force/(np.pi*r_bolt**2))*r_bolt**2/(8*160))   # mm, simply supported plate, 160 MPa
    return dict(cells=n, power_kw=n*area*i*c['u']/1e3, force_kn=force/1e3, rod_mm2=area_rod, plate_mm=t_plate)

def min_load(i, d, p, a=A):
    """Lowest share of the current density i at which H2 in O2 stays at the limit."""
    x = crossover(p, d); return 4*F*x*(1 - a['hto_max'])/a['hto_max']/i
