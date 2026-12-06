# Coil Me Maybe
This work was completed as part of **CHM295H1: Research Experience in Chemistry** at the University of Toronto, presented December 2, 2026 ("Investigating the Effects of Counterion Addition on the Polymer Collapse Transition of Poly(Acrylic Acid) for Monodisperse Nanoparticle Synthesis").

## Summary
This repository contains curve fitting, plotting, and analysis of relative kinematic viscosity of 1 mg/mL poly(acrylate) solutions under the effects of single- and mixed-counterion additions (`Ag_Solo_Data.ipynb`, `Ca_Solo_Data.ipynb`, `Na-Ca_Mix_Data.ipynb`, `Na_Solo_Data.ipynb`) recorded using a Pinkevich viscometer, as well as plotting UV-Visible absorption spectra (`UV-Vis`) collected using a Tecan Infinite M1000 microplate reader following the synthesis of Ag nanoparticles using the polymer collapse technique.

The `Pandas`, `NumPy`, `SciPy`, and `Matplotlib` libraries were used.

## Usage
The notebooks written have each been designed around our specific needs, and many values have been hard-coded. We would recommend using `analysis/curve_fitting.py` to fit similar datasets if applicable. To modify existing graph styles, `analysis/poster-syle-mplstyle` should be checked before modifying in-line code.

## Acknowledgements
I would like to thank my fantastic group members, Sophia, Yeyun, and Alijah, who each contributed equally to this project. I would also like to thank Professor Cynthia Goh and Jiaqi Gong for providing insight into computational aspects and overall project direction.
