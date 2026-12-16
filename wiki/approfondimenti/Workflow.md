# nxsut 3.0 | Workflow

[↑ Wiki](../README.md)

## How it is built

The original EXIOBASE database is updated in terms of electricity supply (from [EMBER](https://ember-energy.org/)) 
and trade mixes (from [ENTSOE](https://transparency.entsoe.eu)) to represent electricity production and trade for the selected year. 
ENTSOE provides data only for European countries: development releases - for internal use only - of *nxsut* included other data from other sources to represent electricity trades for non-EU countries.
*nxsut 3.0*, however, relies only on ENTSOE for licensing purposes. Plus, we did not notice significant differences in electricity carbon footprint of non-EU countries even without applying trade corrections. 

Electricity commodity is *pooled*: this means that, although the original database is in [Isard format](https://mario-suite.readthedocs.io/en/latest/user_guide/transformations/to_chenery_moses.html),
a fictitious activity - *Electricity - supply* - is introduced in each region, absorbing all domestic and imported consumption of electricity of its region. Electricity trade is then represented on the supply matrix,
with a "Chenery-Moses-like" arrangement, where in each region, all *Electricity - supply* activities domestically produce or export a fictitious commodity - *Electricity - need*.
A didactic example is described on the [MARIO documentation](https://mario-suite.readthedocs.io/en/latest/user_guide/advanced/electricity_mix.html)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/electricity_pooling-dark.svg">
  <img alt="Two-region supply-use table before and after electricity pooling: imported electricity leaves the use matrix and reappears in supply, and every sector buys a single 'Electricity - need' commodity." src="../../assets/electricity_pooling.svg">
</picture>

The nxsut build pipeline imports also the procedure provided by [Ghezzi et al](https://doi.org/10.1021/acs.est.5c15099) to introduce
+20 new activities related to innovative steelmaking technologies, including hydrogen production. 
Ghezzi et al also introduce a reallocation of blast furnace gases emissions to the iron and steel manufacturing activity, 
which makes both electricity and steel carbon footprint more aligned to literature ranges in most regions.  

Raw inputs are progressively governed in [**nxbase**](https://enextgen.it/products/nxbase/), the eNextGen data backbone, and reach
this pipeline through nxbase's authenticated read-only API (see *Data access* below).

## Rationale

*nxsut* core use cases are **carbon footprinting** and **modelling**: while the original EXIOBASE Hybrid database refer to 2011, 
we strongly believe using it in 2026 for these specific purposes still makes a lot of sense, thanks to its physical-unit representation of the global economy and to the workflow we put together 
to align its result to more recent literature, where it matters most. A [blogpost on eNextGen's website](https://enextgen.it/en/analyses/electricity-carbon-footprint/)
shows how electricity carbon footprints from nxsut compares with the most authoritative sources in literature. Carbon footprint of steel are aligned to the one showed in Ghezzi et al.
Other work is ongoing - *see section below* - to make these data easily updatable over time and pragmatically useful for these applications. 

## Contents

| Path | What it is |
| --- | --- |
| `gen_v3.ipynb` | v3.0 generator (**current**): MARIO-native pipeline, EMBER supply mix + open ENTSO-E trade mix via the nxbase query API. Fully open input chain — the publishable version. |
| `support/` | Adapters and input files (aggregation maps, EMBER remapping, the nxbase query client) — being retrofitted into nxbase sources per WP0. |
| `paths.yml` | Public template for the per-user paths to raw inputs (EXIOBASE flows, EMBER release) and export target. Fill in your real paths. |

[Steel and hydrogen inventory and placement](Steel_H2.md)

## Requirements

Use Python 3.11 or later. Install the project dependencies and add MARIO to the notebook kernel separately.

- Python with `mario`, instructions [here](https://mario-suite.readthedocs.io/en/latest/setup/index.html)
- EXIOBASE Hybrid v3.3.18 flow files (paths to be configured in `paths.yml`). Note MARIO has an [automatic database downloader](https://mario-suite.readthedocs.io/en/latest/notebooks/parsers/exiobase/hybrid.html#Optional-download-step)

## Data access

The pipeline reads its input data — EMBER electricity supply mixes and ENTSO-E
bilateral trades — from **nxbase's authenticated read-only query API**. You do
**not** need an nxbase checkout, but you do need an nxbase account and a
personal token. Sign in at [enextgen.it](https://enextgen.it), request a token
from the account page, then expose it only through the environment:

```bash
export NXBASE_API_TOKEN="nxb_..."
```

- The API base URL is `nxbase_api` in `paths.yml`
  (default `https://enextgen.it/nxbase-api`).
- `support/nxbase_client.py` wraps the calls (`/data.csv`, `/sets/*`) and
  reshapes the rows into the structures MARIO consumes.
- `support/nxbase_http.py` refuses every remote call without
  `NXBASE_API_TOKEN` and sends it as a Bearer header. Loopback development
  (`http://127.0.0.1:8000`) intentionally remains token-free.
- In GitHub Actions, store the token as the repository/environment secret
  `NXBASE_API_TOKEN` and bind it only on the rebuild step:

  ```yaml
  env:
    NXBASE_API_TOKEN: ${{ secrets.NXBASE_API_TOKEN }}
  ```

Never write a token into `paths.yml`, a notebook, an artifact or a log.

## Versioning

- **v1.0 / v2.0** - legacy supply-mix / + bilateral electricity trades.
  **Internal use only, not included in this public repository**
  (`gen_v1.ipynb` / `gen_v2.ipynb` are git-ignored).
- **v2.1** - *retired* (2026-07-21): the MARIO-native pipeline. Superseded by
  v3.0.
- **v3.0 (current)** — MARIO-native pipeline, open ENTSO-E trade mix
  (`gen_v3.ipynb`). Fully open input chain — the publishable version.

## Ongoing work

- A paper on embedding photovoltaic supply chain is currently under review and will be hopefully embedded soon
- Updates of supply and trade mixes is under investigation for other commodities


[License and attribution](../../README.md#license)
