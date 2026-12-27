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

- N. P. Sakkas, F. Gillung, K. Thummar, R. Abang, and L. Röntzsch, "Advanced pressurized alkaline water electrolysis at high temperatures up to 130 °C," *International Journal of Hydrogen Energy*, vol. 149, Art. no. 150075, 2025, doi: 10.1016/j.ijhydene.2025.150075. https://doi.org/10.1016/j.ijhydene.2025.150075
- F. Gillung, H. S. Dhanani, K. Thummar, B. Bonfanti, A. Ramunni, R. Thür, and L. Röntzsch, "Experimental evaluation of state-of-the-art electrode and separator materials under advanced alkaline water electrolysis operation conditions," *International Journal of Hydrogen Energy*, vol. 267, Art. no. 156997, 2026, doi: 10.1016/j.ijhydene.2026.156997. https://doi.org/10.1016/j.ijhydene.2026.156997
- A. Reimann, P. Kohlenbach, L. Röntzsch, and C. Schneider, "Development and validation of a quasi-2D electrolysis stack model with a focus on dynamic thermal behavior," *International Journal of Hydrogen Energy*, vol. 118, pp. 457–471, 2025, doi: 10.1016/j.ijhydene.2025.03.225. https://doi.org/10.1016/j.ijhydene.2025.03.225

## Other sources

- BTU Cottbus-Senftenberg, Chair of Thermal Energy Technology (2026). Topics for theses (in German), page dated 26.03.2026. https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten
- M. Moreno-González, P. Mardle, S. Zhu, B. Gholamkhass, S. Jones, N. Chen, B. Britton, and S. Holdcroft, "One year operation of an anion exchange membrane water electrolyzer utilizing Aemion+® membrane: Minimal degradation, low H2 crossover and high efficiency," *Journal of Power Sources Advances*, vol. 19, Art. no. 100109, 2023, doi: 10.1016/j.powera.2023.100109. https://doi.org/10.1016/j.powera.2023.100109
- A. Klinger, O. Strobl, H. Michaels, M. Kress, N. Martic, A. Maltenberger, B. Britton, A. Belletti, R.-A. Eichel, and G. Schmid, "Transport of Hydrogen Through Anion Exchange Membranes in Water Electrolysis," *Advanced Materials Interfaces*, vol. 12, Art. no. 2400515, 2024, doi: 10.1002/admi.202400515. https://doi.org/10.1002/admi.202400515
- E. S. Wienken, J. Compart, J. A. Puszkiel, T. Klassen, and J. Jepsen, "Zero-dimensional process simulation model of an anion exchange membrane water electrolyzer system," *Chemical Engineering Journal*, vol. 539, Art. no. 177238, 2026, doi: 10.1016/j.cej.2026.177238. https://doi.org/10.1016/j.cej.2026.177238
- A. Emin, J. Liu, and X. Sun, "Recent Progress in Anion Exchange Membrane Water Electrolysis: From Membrane Materials to System Components," *Membranes*, vol. 16, Art. no. 185, 2026, doi: 10.3390/membranes16060185. https://doi.org/10.3390/membranes16060185
- S. Koh, J. Ha, D. Kim, S. Kim, S. Jin, S. Choi, and B. Lee, "Life cycle and techno-economic assessment of anion exchange membrane electrolysis: Cradle-to-gate supply chain emissions and scale-dependent cost analysis," *Applied Energy*, vol. 427, Art. no. 128940, 2027, doi: 10.1016/j.apenergy.2026.128940. https://doi.org/10.1016/j.apenergy.2026.128940
- R. L. LeRoy, C. T. Bowen, and D. J. LeRoy, "The Thermodynamics of Aqueous Water Electrolysis," *Journal of The Electrochemical Society*, vol. 127, pp. 1954–1962, 1980, doi: 10.1149/1.2130044. https://doi.org/10.1149/1.2130044

## Limits

See the section *Limitations* in the paper. Assumed inputs are marked as assumed in its tables.

## Licence

Code, text and figures: [MIT](LICENSE).
