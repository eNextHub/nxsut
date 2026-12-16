# nxsut 3.0 - Global Environmentally-Extended Supply-Use table in physical units

This repository contains the code required to generate the supply-use database for environmental impact analysis built by [**eNextGen**](https://enextgen.it/en/) and the SESAM research group of Politecnico di Milano
on top of [**EXIOBASE Hybrid v3.3.18**](https://zenodo.org/records/10148587) with [**MARIO**](https://github.com/it-is-me-mario/MARIO).

The database for 2023-2025 is available on [**Zenodo**](https://doi.org/10.5281/zenodo.21638002)

## Wiki

[English workflow](wiki/approfondimenti/Workflow.md) | [Data access](wiki/approfondimenti/Workflow.md#data-access) | [Steel and hydrogen](wiki/approfondimenti/Steel_H2.md)

[Indice](wiki/README.md) | [Uso](wiki/Uso.md) | [Metodo](wiki/Metodo.md) | [Sviluppo](wiki/Sviluppo.md)

Use [gen_v3.ipynb](gen_v3.ipynb) to generate a table. Configure [paths.yml](paths.yml) and provide the hosted API token through the environment only.

## License

Licensed under **Creative Commons Attribution-ShareAlike 4.0 International
(CC BY-SA 4.0)** — see [`LICENSE`](LICENSE). Share and adapt for any purpose,
including commercially, with appropriate credit and under the same license
(ShareAlike). nxsut derives from EXIOBASE Hybrid v3.3.18 (CC BY-SA 4.0), so the
ShareAlike term is inherited.

Copyright © 2026 Nicolò Golinucci (eNextGen), Lorenzo Rinaldi (Department of Energy, Politecnico di Milano). 

Attribute as:
*"nxsut 3.0 — Nicolò Golinucci & Lorenzo Rinaldi, eNextGen (CC BY-SA 4.0)"*.
