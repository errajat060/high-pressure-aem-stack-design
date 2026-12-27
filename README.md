# How much pressure should an AEM electrolysis stack deliver?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb)

The question comes from the public thesis topics of the Chair of Thermal Energy Technology at BTU Cottbus-Senftenberg: *Auslegung einer Hochdruck-AEM-Elektrolyse-Zelle / eines Hochdruck-AEM-Elektrolyse-Zellstapels* ([list of topics](https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Results

- The model predicts 0.19 % hydrogen in oxygen where 0.2 % was measured (point not used for the fit)
- A 115 µm membrane allows about 9 bar if the stack must run down to 20 % load
- Hydrogen at 350 bar costs 4.71 EUR/kg from a 1.5 bar stack and 6.40 EUR/kg from a 35 bar stack

![Main result](figures/fig3_cost.png)

## The same model in three programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy with HiGHS, pandas) | [python/model.py](python/model.py) | main model, all figures |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation, own figure |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |

The tests compare the results of all three programs.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python -m pytest tests
```

In MATLAB run `matlab/model.m`. In GAMS open the folder `gams` and run `model.gms`; the free demo licence is enough.

## Work from BTU Cottbus-Senftenberg that this study builds on or relates to

- Sakkas, N. P., Gillung, F., Thummar, K., Abang, R., Röntzsch, L. (2025). Advanced pressurized alkaline water electrolysis at high temperatures up to 130 °C. International Journal of Hydrogen Energy 149, 150075. https://doi.org/10.1016/j.ijhydene.2025.150075
- Gillung, F., Dhanani, H. S., Thummar, K., Bonfanti, B., Ramunni, A., Thür, R., Röntzsch, L. (2026). Experimental evaluation of state-of-the-art electrode and separator materials under advanced alkaline water electrolysis operation conditions. International Journal of Hydrogen Energy 267, 156997. https://doi.org/10.1016/j.ijhydene.2026.156997
- Reimann, A., Kohlenbach, P., Röntzsch, L., Schneider, C. (2025). Development and validation of a quasi-2D electrolysis stack model with a focus on dynamic thermal behavior. International Journal of Hydrogen Energy 118, 457-471. https://doi.org/10.1016/j.ijhydene.2025.03.225

## Other sources

- BTU Cottbus-Senftenberg, Chair of Thermal Energy Technology (2026). Topics for theses (in German), page dated 26.03.2026. https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten
- Moreno-González, M., Mardle, P., Zhu, S., Gholamkhass, B., Jones, S., Chen, N., Britton, B., Holdcroft, S. (2023). One year operation of an anion exchange membrane water electrolyzer utilizing Aemion+® membrane: Minimal degradation, low H2 crossover and high efficiency. Journal of Power Sources Advances 19, 100109. https://doi.org/10.1016/j.powera.2023.100109
- Klinger, A., Strobl, O., Michaels, H., Kress, M., Martic, N., Maltenberger, A., Britton, B., Belletti, A., Eichel, R., Schmid, G. (2024). Transport of Hydrogen Through Anion Exchange Membranes in Water Electrolysis. Advanced Materials Interfaces 12, 2400515. https://doi.org/10.1002/admi.202400515
- Wienken, E. S., Compart, J., Puszkiel, J. A., Klassen, T., Jepsen, J. (2026). Zero-dimensional process simulation model of an anion exchange membrane water electrolyzer system. Chemical Engineering Journal 539, 177238. https://doi.org/10.1016/j.cej.2026.177238
- Emin, A., Liu, J., Sun, X. (2026). Recent Progress in Anion Exchange Membrane Water Electrolysis: From Membrane Materials to System Components. Membranes 16, 185. https://doi.org/10.3390/membranes16060185
- Koh, S., Ha, J., Kim, D., Kim, S., Jin, S., Choi, S., Lee, B. (2027). Life cycle and techno-economic assessment of anion exchange membrane electrolysis: Cradle-to-gate supply chain emissions and scale-dependent cost analysis. Applied Energy 427, 128940. https://doi.org/10.1016/j.apenergy.2026.128940
- LeRoy, R. L., Bowen, C. T., LeRoy, D. J. (1980). The Thermodynamics of Aqueous Water Electrolysis. Journal of The Electrochemical Society 127, 1954-1962. https://doi.org/10.1149/1.2130044

## Limits

See the section *Limits* in the paper. Assumed inputs are marked as assumed in its tables.

## Licence

Code, text and figures: [MIT](LICENSE).
