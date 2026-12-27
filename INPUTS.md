# Input values and where they come from

The values stand in [python/model.py](python/model.py). "Own assumption" means that I chose the value and no source proves it.

| Input | Value | Source |
|---|---|---|
| Hydrogen permeability | 1.65e-16 mol/(s cm Pa) at 60 °C | [Moreno-González et al. (2023)](https://doi.org/10.1016/j.powera.2023.100109) |
| Voltage points at 80 °C | 1.8 V at 1.6 A/cm², 2.0 V at 2.5 A/cm² | [Moreno-González et al. (2023)](https://doi.org/10.1016/j.powera.2023.100109) |
| Resistance and wet membrane thickness | 0.103 ohm cm², 115 µm | [Moreno-González et al. (2023)](https://doi.org/10.1016/j.powera.2023.100109) |
| Limit for hydrogen in oxygen | 1.5 % | [Moreno-González et al. (2023)](https://doi.org/10.1016/j.powera.2023.100109) |
| Tafel slope of both electrodes | 100 mV per decade | own assumption |
| Cell cost | 5000 EUR/m², 12.6 % per year | own assumption |
| Compressor to 350 bar | 3 stages, 55 % efficiency | own assumption |
| Electricity price | 89.3 EUR/MWh, mean of 2025 | [Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de) |
| Full-load hours | 5000 a year | own assumption |

All references of the study are in the [README](README.md#thanks-to-the-authors-this-work-relies-on) and in the [paper](paper/paper.pdf).
