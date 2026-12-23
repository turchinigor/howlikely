# Data sources

`data/raw/` and `data/processed/` are git-ignored. Download the files below and put them in the
folders shown. Never edit a raw file: fix things in code and write the result to `data/processed/`.

## `raw/ihme_gbd2023_road/` (main source)

- **File:** `IHME-GBD_2023_DATA-road_accidents.csv`
- **From:** IHME GBD Results tool, https://vizhub.healthdata.org/gbd-results/
- **Downloaded:** 2026-11-17
- **Query:** Deaths; Number + Rate; 204 countries; 2023; Both / Male / Female;
  All ages + Age-standardized; causes: Transport injuries, Road injuries, Pedestrian, Cyclist,
  Motorcyclist, Motor vehicle, Other road, Other transport injuries
- **License:** IHME free-of-charge non-commercial user agreement. TODO: confirm public display
  and redistribution terms.
- **Cite:** Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023
  (GBD 2023) Results. Seattle, United States: Institute for Health Metrics and Evaluation (IHME),
  2024. Available from https://vizhub.healthdata.org/gbd-results/.

## `raw/ihme_gbd2023_all_causes/` (first exploration, all causes)

- **Files:** `IHME-GBD_2023_DATA-91e6e136-1.csv` (full precision) and `table_exports/` (36
  `gbd_results_*.csv` files, values rounded to 2 decimals), plus `citation.txt`
- **From:** IHME GBD Results tool
- **Downloaded:** 2026-11-15
- **Query:** Deaths; Rate; 204 countries; 2023; Male / Female; 5-year age groups + All ages +
  Age-standardized; 36 causes
- **Note:** the table exports are rounded, so small rates show as 0.00.
- **License / cite:** as above

## `raw/ihme_gbd2023_road_moldova_years/` (Moldova over time)

- **Files:** `IHME-GBD_2023_DATA-af4f3a37-1.csv`, plus `citation.txt`
- **From:** IHME GBD Results tool
- **Downloaded:** 2026-12-23
- **Query:** Deaths; Number + Rate; Republic of Moldova; 1980-2023; Both / Male / Female;
  All ages + Age-standardized; Road injuries
- **Note:** 396 rows, no missing values. The 2023 numbers match `raw/ihme_gbd2023_road/`.
- **License / cite:** as above

## `raw/who_gsrrs2023/`

- **File:** `gsrrs23-indicators-for-participating-countries-or-territories.xlsx`
  (sheets: `Indicators`, 173 rows x 228 columns; `Notes`)
- **From:** WHO Global status report on road safety 2023. TODO: add the exact download URL.
- **Downloaded:** 2026-11-17
- **Law levels 0-3:** explained in the definitions annex of the report,
  https://www.who.int/publications/i/item/9789240086517
- **License:** CC BY-NC-SA 3.0 IGO (from the file's `Notes` sheet).
- **Cite:** Global status report on road safety 2023: country and territory profiles. Geneva:
  World Health Organization; 2023.

## `raw/worldbank_gdp/`

- **File:** `gdp_per_capita_ppp_2023.json`
- **From:** World Bank API,
  https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.KD?date=2023&format=json&per_page=400
- **Downloaded:** 2026-12-03 (World Bank data last updated 2026-11-11)
- **Query:** `NY.GDP.PCAP.PP.KD`, GDP per capita, PPP (constant 2021 international $), 2023
- **Note:** 8 countries in the WHO join have no 2023 value.
- **License:** CC BY 4.0 (shown on the indicator page, checked 2026-12-23). Give credit and say
  if the data was changed.
- **Cite:** World Bank, World Development Indicators, NY.GDP.PCAP.PP.KD.

## `raw/mediacloud/`

- **Files:** `sample_2023_MDA.csv`, `sample_2023_ROU.csv`, `sample_2023_BLR.csv` (5,000 random
  stories each: id, date, outlet, language, title, url), written by `notebooks/03_news_coverage.ipynb`.
  `story_counts_2023.csv` is from a first keyword method that was dropped.
- **From:** Media Cloud search API (`mediacloud` Python package 5.2.0), https://www.mediacloud.org/.
  Needs a free account; the API token is read from the `MC_API_TOKEN` environment variable.
- **Downloaded:** 2026-12-16 (first 1,000 per country) and 2026-12-21 (the other 4,000)
- **Query:** `story_sample("*")`, 2023-01-01 to 2023-12-31. Outlets from the National collections,
  Moldova 34412319, Romania 34412235 and Belarus 34412217, minus outlets tagged with another country.
- **Labels:** `processed/crash_labels_2023.csv`, one row per sampled story, labelled from
  the title by Claude, unsure ones by Igor (see notebook 03). Not reproducible by code: keep a copy.
  A copy without titles (`country, id, url, label, where`) is committed as
  `labels/crash_labels_2023.csv`, exported in notebook 04.
- **License:** Media Cloud's terms allow publishing counts and analyses. They give no rights to
  the stories themselves (titles, text), which belong to the outlets, so titles are not committed.
- **Cite:** Roberts, H. et al. (2021). Media Cloud: Massive Open Source Collection of Global News
  on the Open Web. Proceedings of the International AAAI Conference on Web and Social Media, 15(1).

## Country codes and regions (no download)

- **From:** the `country-converter` Python package (1.3.2), which ships its own country table.
- **Used for:** ISO3 codes (for maps) and UN M49 sub-regions (e.g. "Eastern Europe"), matched on
  the GBD country name. All 204 GBD countries match.
- **Cite:** Stadler, K. (2017). The country converter coco - a Python package for converting
  country names between different classification schemes. Journal of Open Source Software, 2(16).
