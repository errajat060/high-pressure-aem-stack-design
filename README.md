# How much pressure should an AEM electrolysis stack deliver?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/high-pressure-aem-stack-design/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/high-pressure-aem-stack-design/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/high-pressure-aem-stack-design/)
[![Cite this work](https://img.shields.io/badge/cite-CITATION.cff-blue)](CITATION.cff)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://img.shields.io/badge/portfolio-12%20projects-1f5fa8)](https://github.com/errajat060/energy-modelling-projects)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](python)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](python)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](python)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](python)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c)](python)
[![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](matlab)
[![GAMS](https://img.shields.io/badge/GAMS-1f4e79)](gams)
[![Solver: CONOPT](https://img.shields.io/badge/solver-CONOPT-6a4c93)](gams)
[![Excel](https://img.shields.io/badge/Excel-217346)](results/calculator.xlsx)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](notebook.ipynb)

**Run it in your browser and move the sliders:**
[![Launch on Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/errajat060/high-pressure-aem-stack-design/main?urlpath=lab/tree/notebook.ipynb)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/errajat060/high-pressure-aem-stack-design/blob/main/notebook.ipynb)

Binder needs no account; the first start can take a few minutes. Colab needs a Google account.

[Read the paper (PDF)](paper/paper.pdf) · [Open the notebook](notebook.ipynb) · [Excel calculator](results/calculator.xlsx) · [All results in Excel](results/all_results.xlsx) · [Setup guide](SETUP.md) · [Lesson](LESSON.md) · [Slides on all five studies](https://github.com/errajat060/electrolyzer-day-ahead-market-2025/raw/main/docs/overview.pptx)

![Animation of the main result](figures/animation.gif)

## New to the topic? Start here

Hydrogen is stored at high pressure, so it seems clever to make it at high pressure straight away. The catch is the thin membrane inside the cell. The higher the pressure, the more hydrogen leaks through it into the oxygen, and that mixture becomes dangerous. This study looks for the pressure that gives the cheapest safe hydrogen.

**[Open the animated page](https://errajat060.github.io/high-pressure-aem-stack-design/)**: charts, sliders and a 3D view in the browser, no installation.

**Guess first:** Would you build the stack for 35 bar to save the compressor?

<details>
<summary>Show the answer</summary>

Not in this model. At 35 bar the hydrogen costs 6.40 EUR/kg, at 1.5 bar with a compressor 4.71 EUR/kg. The thick membrane needed for safety wastes more electricity than the compressor uses.

</details>

Want to understand the calculation? The [lesson](LESSON.md) builds it up step by step.

## Results

- The model predicts 0.19 % hydrogen in oxygen where 0.2 % was measured (point not used for the fit)
- A 115 µm membrane allows about 9 bar if the stack must run down to 20 % load
- Hydrogen at 350 bar costs 4.71 EUR/kg from a 1.5 bar stack and 6.40 EUR/kg from a 35 bar stack

![Main result](figures/fig3_cost.png)

## One question, several programs

| Program | File | Job |
|---|---|---|
| Python (NumPy, SciPy, pandas) | [python/model.py](python/model.py) | main model |
| Python (Matplotlib) | [python/run_all.py](python/run_all.py), [python/animate.py](python/animate.py) | figures and animation |
| MATLAB R2026b | [matlab/model.m](matlab/model.m) | independent calculation |
| MATLAB R2026b | [matlab/explore.m](matlab/explore.m) | price of a lower minimum load, solved with fminbnd |
| GAMS 55 | [gams/model.gms](gams/model.gms) | optimization |
| GAMS 55 | [gams/explore.gms](gams/explore.gms) | the same six cases as a nonlinear program |
| Excel | [results/calculator.xlsx](results/calculator.xlsx) | change an input, see the result, no code needed |
| Python and JavaScript (Plotly) | [python/reading_page.py](python/reading_page.py), [open the page](https://errajat060.github.io/high-pressure-aem-stack-design/) | animated reading page with sliders |
| Excel | [results/all_results.xlsx](results/all_results.xlsx) | all result tables in one file |
| VS Code | [.vscode/tasks.json](.vscode/tasks.json) | **Terminal > Run Task** starts Python, GAMS, MATLAB or the comparison |
| Jupyter | [notebook.ipynb](notebook.ipynb) | short guided tour |
| Input values | [INPUTS.md](INPUTS.md) | every input with its source |
| Run logs | [logs](logs) | what Python, GAMS and MATLAB printed in the last run |
| Lesson | [LESSON.md](LESSON.md) | the idea explained step by step, with code and an exercise |
| LaTeX | [paper/paper.tex](paper/paper.tex) | paper |

### Same question, same answer

| Result | Python | MATLAB | GAMS | Excel |
|---|---|---|---|---|
| Cost at 10 bar, 20 % minimum load, EUR/kg | 5.0219 | 5.0219 | 5.0219 |  |
| Cost at 10 bar, 60 % minimum load, EUR/kg | 4.7230 | 4.7230 | 4.7230 |  |
| Membrane at 10 bar, 20 % minimum load, µm | 215.8 | 215.8 | 215.8 |  |

An empty field means that the program was not used for this number. The [tests](tests) compare the programs after every change, GitHub runs them on Linux and Windows, and I ran them on a Mac.

## Knowledge used in this project

**Engineering and economics:** electrochemistry, gas permeation and safety limits, model calibration and testing against a measurement, mechanical design of a pressurized stack, constrained nonlinear optimization.

**Software:** Python, NumPy, SciPy, pandas, Matplotlib, Jupyter, MATLAB, GAMS, Excel, LaTeX, Git and GitHub Actions.

## Data

The CSV and JSON files in `results/` were produced by the programs in this repository and may be reused under the MIT licence. Input values taken from other people are cited where they are used; my own assumptions are marked as assumed in the tables of the paper.

## Run it

```bash
pip install -r requirements.txt
python python/run_all.py
python python/animate.py
python python/reading_page.py
python -m pytest tests
```

In MATLAB run `matlab/model.m` and `matlab/explore.m`; no toolbox is needed. In GAMS open the folder `gams` and run the two `.gms` files; the free demo licence is enough. New to these programs? The [setup guide](SETUP.md) explains every step.

## Where the question comes from

It is based on the public thesis topics of the Chair of Thermal Energy Technology at BTU Cottbus-Senftenberg: *Auslegung einer Hochdruck-AEM-Elektrolyse-Zelle / eines Hochdruck-AEM-Elektrolyse-Zellstapels* ([list of topics](https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten)). This is an independent working paper. It is not peer reviewed, and it is not a publication of the university or the chair.

## Thanks to the authors this work relies on

### BTU Cottbus-Senftenberg

- N. P. Sakkas, F. Gillung, K. Thummar, R. Abang, and L. Röntzsch, "Advanced pressurized alkaline water electrolysis at high temperatures up to 130 °C," *International Journal of Hydrogen Energy*, vol. 149, Art. no. 150075, 2025, doi: 10.1016/j.ijhydene.2025.150075. https://doi.org/10.1016/j.ijhydene.2025.150075
- F. Gillung, H. S. Dhanani, K. Thummar, B. Bonfanti, A. Ramunni, R. Thür, and L. Röntzsch, "Experimental evaluation of state-of-the-art electrode and separator materials under advanced alkaline water electrolysis operation conditions," *International Journal of Hydrogen Energy*, vol. 267, Art. no. 156997, 2026, doi: 10.1016/j.ijhydene.2026.156997. https://doi.org/10.1016/j.ijhydene.2026.156997
- A. Reimann, P. Kohlenbach, L. Röntzsch, and C. Schneider, "Development and validation of a quasi-2D electrolysis stack model with a focus on dynamic thermal behavior," *International Journal of Hydrogen Energy*, vol. 118, pp. 457–471, 2025, doi: 10.1016/j.ijhydene.2025.03.225. https://doi.org/10.1016/j.ijhydene.2025.03.225

### Other sources

- BTU Cottbus-Senftenberg, Chair of Thermal Energy Technology (2026). Topics for theses (in German), page dated 26.03.2026. https://www.b-tu.de/fg-thermische-energietechnik/lehre/abschlussarbeiten
- M. Moreno-González, P. Mardle, S. Zhu, B. Gholamkhass, S. Jones, N. Chen, B. Britton, and S. Holdcroft, "One year operation of an anion exchange membrane water electrolyzer utilizing Aemion+® membrane: Minimal degradation, low H2 crossover and high efficiency," *Journal of Power Sources Advances*, vol. 19, Art. no. 100109, 2023, doi: 10.1016/j.powera.2023.100109. https://doi.org/10.1016/j.powera.2023.100109
- A. Klinger, O. Strobl, H. Michaels, M. Kress, N. Martic, A. Maltenberger, B. Britton, A. Belletti, R.-A. Eichel, and G. Schmid, "Transport of Hydrogen Through Anion Exchange Membranes in Water Electrolysis," *Advanced Materials Interfaces*, vol. 12, Art. no. 2400515, 2024, doi: 10.1002/admi.202400515. https://doi.org/10.1002/admi.202400515
- E. S. Wienken, J. Compart, J. A. Puszkiel, T. Klassen, and J. Jepsen, "Zero-dimensional process simulation model of an anion exchange membrane water electrolyzer system," *Chemical Engineering Journal*, vol. 539, Art. no. 177238, 2026, doi: 10.1016/j.cej.2026.177238. https://doi.org/10.1016/j.cej.2026.177238
- A. Emin, J. Liu, and X. Sun, "Recent Progress in Anion Exchange Membrane Water Electrolysis: From Membrane Materials to System Components," *Membranes*, vol. 16, Art. no. 185, 2026, doi: 10.3390/membranes16060185. https://doi.org/10.3390/membranes16060185
- S. Koh, J. Ha, D. Kim, S. Kim, S. Jin, S. Choi, and B. Lee, "Life cycle and techno-economic assessment of anion exchange membrane electrolysis: Cradle-to-gate supply chain emissions and scale-dependent cost analysis," *Applied Energy*, vol. 427, Art. no. 128940, 2027, doi: 10.1016/j.apenergy.2026.128940. https://doi.org/10.1016/j.apenergy.2026.128940
- R. L. LeRoy, C. T. Bowen, and D. J. LeRoy, "The Thermodynamics of Aqueous Water Electrolysis," *Journal of The Electrochemical Society*, vol. 127, pp. 1954–1962, 1980, doi: 10.1149/1.2130044. https://doi.org/10.1149/1.2130044

## Limits

See the section *Limitations* in the paper.

## The other studies in this series

- [Mass and energy balance of a small alkaline electrolysis plant](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [Which metal hydride pair compresses hydrogen best with low-grade heat?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [Pipeline or on-site electrolysis? Hydrogen for a 100 MW consumer in south-west Germany](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [What is a flexible electrolyzer worth on the German electricity market of 2025?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)

## Licence

Code, text and figures: [MIT](LICENSE).
