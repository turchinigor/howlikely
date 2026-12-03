from pathlib import Path

import polars as pl
import polars.selectors as cs

ROOT = Path(__file__).parents[2]
ROAD_PATH = ROOT / "data/raw/ihme_gbd2023_road/IHME-GBD_2023_DATA-road_accidents.csv"
WHO_PATH = (
    ROOT
    / "data/raw/who_gsrrs2023/gsrrs23-indicators-for-participating-countries-or-territories.xlsx"
)


def load_road_data(path=ROAD_PATH):
    return (
        pl.read_csv(path)
        # IDs and columns that hold a single value everywhere
        .drop(cs.ends_with("_id"), "measure_name", "population_group_name")
        .rename(
            {
                "location_name": "country",
                "sex_name": "sex",
                "age_name": "age",
                "cause_name": "cause",
            }
        )
        # one row per country/sex/age/cause/year; Number and Rate become columns
        .pivot(
            on="metric_name",
            index=["country", "sex", "age", "cause", "year"],
            values=["val", "upper", "lower"],
        )
        .rename(
            {
                "val_Number": "deaths",
                "lower_Number": "deaths_lower",
                "upper_Number": "deaths_upper",
                "val_Rate": "rate",
                "lower_Rate": "rate_lower",
                "upper_Rate": "rate_upper",
            }
        )
    )


def load_who_laws(path=WHO_PATH):
    # Row 1 holds codes (CP_0, ...); the readable column names are in row 2
    who = pl.read_excel(path, sheet_name="Indicators", read_options={"header_row": 1})
    # Law levels: 3 = meets WHO best practice, down to 1 = weakest, 0 = not validated
    return who.select(
        iso3="ISO_3 country name",
        who_country="Country name",
        income="Income group",
        speed="Legislation setting appropriate urban speed limits for passenger cars and motorcycles",  # noqa: E501
        drink="Legislation on drink driving",
        helmet="Legislation requiring adult motorcycle riders to wear a helmet properly fastened that meets appropriate standards",  # noqa: E501
        seatbelt="Legislation on the use of seat belts for all motor vehicle occupants (UNVTI 8a)",
        child_restraint="Legislation requiring the use of child safety restraint systems that meet appropriate standards",  # noqa: E501
    )
