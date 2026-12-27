# Lesson: Pressure, leakage and money in one cell

By Rajat Kumar. For readers who know school physics and a little Python. About 20 minutes.

Open a terminal in the folder `python`, start `python` and type the blocks one after the other. The outputs below come from running exactly this code.

**What you will be able to do:** calculate the gas purity of an electrolysis cell and explain why high pressure is not free.

## 1. Two measured points are enough for a simple voltage model

A paper by Moreno-González et al. (2023) reports 1.8 V at 1.6 A/cm² and 2.0 V at 2.5 A/cm². The model has two unknowns, a resistance and an exchange current density. Two points, two unknowns: they can be solved exactly.

```python
from model import *

print('resistance', round(R_TOT, 4), 'ohm cm2')
print('voltage at 1.6 and 2.5 A/cm2:', round(float(voltage(1.6)), 3), round(float(voltage(2.5)), 3), 'V')
```

Output:

```text
resistance 0.2007 ohm cm2
voltage at 1.6 and 2.5 A/cm2: 1.8 2.0 V
```

The model hits both points because it was built from them. That proves nothing yet.

## 2. A real test uses a number the model has not seen

The same paper measured 0.2 % hydrogen in the oxygen at a small current. The model never used this number.

```python
print('predicted:', round(100*float(hto(0.2, D0, 1.013 - p_sat(70))), 2), '%')
```

Output:

```text
predicted: 0.19 %
```

## 3. Leakage

Hydrogen pushes through the membrane in proportion to pressure and in inverse proportion to thickness. Double the pressure and you double the leak; double the thickness and you halve it. The oxygen that dilutes the leak comes from the current, so low load is the dangerous case.

```python
for p in (1.5, 10, 35):
    print(f'{p:4} bar: lowest safe load {100*float(min_load(1.6, D0, p)):.0f} %')
```

Output:

```text
 1.5 bar: lowest safe load 3 %
  10 bar: lowest safe load 23 %
  35 bar: lowest safe load 80 %
```

## 4. The price of safety

A thicker membrane is safe but has more resistance, so every kilogram costs more electricity.

```python
for p in (1.5, 10, 35):
    o = optimum(p); print(f'{p:4} bar: {o["d_um"]:.0f} micrometre, {o["cost"]:.2f} EUR/kg')
```

Output:

```text
 1.5 bar: 32 micrometre, 4.71 EUR/kg
  10 bar: 216 micrometre, 5.02 EUR/kg
  35 bar: 300 micrometre, 6.40 EUR/kg
```

## Exercise

Suppose a new membrane leaks half as much. Set `model.PERM` to half its value in a script of your own. Which pressure does the 115 µm membrane then allow at 20 % load? Try it on paper first: section 3 is all you need.

## Continue

The full story with sources is in the [paper](paper/paper.pdf). To install the programs see the [setup guide](SETUP.md). Text and code: [MIT licence](LICENSE).
