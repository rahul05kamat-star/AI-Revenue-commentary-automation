import json
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "output"
    / "FP&A_Sales_Model with AI Commentary BASE.xlsx"
)

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_FILE = (
    OUTPUT_DIR
    / "variance_analysis.json"
)


# ============================================================
# WORKBOOK SETTINGS
# ============================================================

SHEET_NAME = "Revenue KPIs"
TRAIN_SHEET = "Train"

YEAR_CELL = "C2"
MONTH_CELL = "F2"

REGION_DRIVER_CELL = "F5"
PRODUCT_DRIVER_CELL = "F14"


# ============================================================
# START
# ============================================================

print("=" * 70)
print("SCRIPT 11 - REVENUE VARIANCE DECOMPOSITION")
print("=" * 70)

print(f"\nInput file:")
print(INPUT_FILE)


if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"\nInput workbook not found:\n{INPUT_FILE}"
    )


# ============================================================
# LOAD WORKBOOK
# ============================================================

# data_only=True is important here.
# C6 contains an Excel formula and we need its calculated value.

wb_values = load_workbook(
    INPUT_FILE,
    data_only=True
)

ws = wb_values[SHEET_NAME]


# ============================================================
# READ YEAR / MONTH
# ============================================================

year_value = ws[YEAR_CELL].value
month_value = ws[MONTH_CELL].value

if year_value is None:
    raise ValueError(
        f"{SHEET_NAME}!{YEAR_CELL} is empty."
    )

if month_value is None:
    raise ValueError(
        f"{SHEET_NAME}!{MONTH_CELL} is empty."
    )


year = int(year_value)

month_name = str(month_value).strip()


# ============================================================
# CREATE REPORTING PERIOD
# ============================================================

period = pd.to_datetime(
    f"1 {month_name} {year}",
    format="%d %B %Y"
)

print(
    f"Reporting period: "
    f"{period.strftime('%d-%b-%Y')}"
)


# ============================================================
# READ DRIVER SELECTIONS
# ============================================================

region_driver = str(
    ws[REGION_DRIVER_CELL].value
).strip()

product_driver = str(
    ws[PRODUCT_DRIVER_CELL].value
).strip()


print(
    f"Region commentary by: "
    f"{region_driver}"
)

print(
    f"Product commentary by: "
    f"{product_driver}"
)


# ============================================================
# LOAD TRAIN DATA
# ============================================================

print("\nLoading Train data...")

df = pd.read_excel(
    INPUT_FILE,
    sheet_name=TRAIN_SHEET
)


# ============================================================
# NORMALISE COLUMNS
# ============================================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

df["Sales"] = pd.to_numeric(
    df["Sales"],
    errors="coerce"
).fillna(0)

df = df.dropna(
    subset=["Order Date"]
)


# ============================================================
# COLUMN MAPPING
# ============================================================

DIMENSION_COLUMNS = {

    "Region":
        "Region",

    "City":
        "City",

    "State":
        "State",

    "Customer":
        "Customer Name",

    "Product":
        "Product Name",

    "Sub-Category":
        "Sub-Category",

}


# ============================================================
# VALIDATE DRIVER SELECTIONS
# ============================================================

if region_driver not in DIMENSION_COLUMNS:

    raise ValueError(
        f"Invalid Region driver: "
        f"{region_driver}"
    )


if product_driver not in DIMENSION_COLUMNS:

    raise ValueError(
        f"Invalid Product driver: "
        f"{product_driver}"
    )


# ============================================================
# YTD PERIODS
# ============================================================

current_start = pd.Timestamp(
    year,
    1,
    1
)

current_end = period


prior_year = year - 1

prior_start = pd.Timestamp(
    prior_year,
    1,
    1
)

prior_end = pd.Timestamp(
    prior_year,
    period.month,
    period.day
)


# ============================================================
# FILTER CURRENT / PRIOR YTD
# ============================================================

current_df = df[
    (df["Order Date"] >= current_start)
    &
    (df["Order Date"] <= current_end)
].copy()


prior_df = df[
    (df["Order Date"] >= prior_start)
    &
    (df["Order Date"] <= prior_end)
].copy()


# ============================================================
# OVERALL REVENUE
# ============================================================

current_revenue = (
    current_df["Sales"].sum()
)

prior_revenue = (
    prior_df["Sales"].sum()
)

total_variance = (
    current_revenue
    - prior_revenue
)

if prior_revenue != 0:

    total_growth = (
        total_variance
        / prior_revenue
    )

else:

    total_growth = None


print("\nOverall Revenue")

print(
    f"Current YTD: "
    f"${current_revenue:,.0f}"
)

print(
    f"Prior YTD:   "
    f"${prior_revenue:,.0f}"
)

print(
    f"Variance:    "
    f"${total_variance:,.0f}"
)

if total_growth is not None:

    print(
        f"Growth:      "
        f"{total_growth:.1%}"
    )


# ============================================================
# DRIVER CALCULATION
# ============================================================

def calculate_drivers(
    current_data,
    prior_data,
    dimension,
    threshold
):

    column = DIMENSION_COLUMNS[
        dimension
    ]

    current_grouped = (
        current_data
        .groupby(column)["Sales"]
        .sum()
    )

    prior_grouped = (
        prior_data
        .groupby(column)["Sales"]
        .sum()
    )

    combined = pd.concat(
        [
            current_grouped.rename(
                "current"
            ),

            prior_grouped.rename(
                "prior"
            )
        ],
        axis=1
    ).fillna(0)


    combined["variance"] = (
        combined["current"]
        - combined["prior"]
    )


    combined["abs_variance"] = (
        combined["variance"]
        .abs()
    )


    # Sort largest contributors first

    combined = combined.sort_values(
        "abs_variance",
        ascending=False
    )


    # --------------------------------------------------------
    # Material drivers
    # --------------------------------------------------------

    material = combined[
        combined["abs_variance"]
        >= threshold
    ].copy()


    # --------------------------------------------------------
    # Other variance
    # --------------------------------------------------------

    material_variance = (
        material["variance"].sum()
    )

    other_variance = (
        combined["variance"].sum()
        - material_variance
    )


    # --------------------------------------------------------
    # Driver records
    # --------------------------------------------------------

    drivers = []


    for driver, row in material.iterrows():

        current_value = float(
            row["current"]
        )

        prior_value = float(
            row["prior"]
        )

        variance_value = float(
            row["variance"]
        )


        if prior_value != 0:

            variance_pct = (
                variance_value
                / prior_value
            )

        else:

            variance_pct = None


        drivers.append({

            "driver":
                str(driver),

            "current_revenue":
                round(
                    current_value,
                    2
                ),

            "prior_revenue":
                round(
                    prior_value,
                    2
                ),

            "variance":
                round(
                    variance_value,
                    2
                ),

            "variance_pct":
                (
                    round(
                        variance_pct,
                        4
                    )
                    if variance_pct
                    is not None
                    else None
                )
        })


    return {

        "dimension":
            dimension,

        "drivers":
            drivers,

        "other_variance":
            round(
                float(
                    other_variance
                ),
                2
            )
    }


# ============================================================
# SECTION CALCULATION
# ============================================================

def process_section(
    section_name,
    current_data,
    prior_data,
    dimension,
    threshold
):

    current_revenue = (
        current_data["Sales"].sum()
    )

    prior_revenue = (
        prior_data["Sales"].sum()
    )

    variance = (
        current_revenue
        - prior_revenue
    )


    if prior_revenue != 0:

        growth = (
            variance
            / prior_revenue
        )

    else:

        growth = None


    drivers = calculate_drivers(
        current_data,
        prior_data,
        dimension,
        threshold
    )


    return {

        "section":
            section_name,

        "dimension":
            dimension,

        "current_revenue":
            round(
                float(
                    current_revenue
                ),
                2
            ),

        "prior_revenue":
            round(
                float(
                    prior_revenue
                ),
                2
            ),

        "variance":
            round(
                float(
                    variance
                ),
                2
            ),

        "growth":
            (
                round(
                    float(growth),
                    4
                )
                if growth is not None
                else None
            ),

        "drivers":
            drivers["drivers"],

        "other_variance":
            drivers["other_variance"]
    }


# ============================================================
# OUTPUT
# ============================================================

output = {

    "metadata": {

        "year":
            year,

        "month":
            month_name,

        "reporting_period":
            period.strftime(
                "%Y-%m-%d"
            ),

        "current_ytd_revenue":
            round(
                float(
                    current_revenue
                ),
                2
            ),

        "prior_ytd_revenue":
            round(
                float(
                    prior_revenue
                ),
                2
            ),

        "total_variance":
            round(
                float(
                    total_variance
                ),
                2
            ),

        "total_growth":
            (
                round(
                    float(
                        total_growth
                    ),
                    4
                )
                if total_growth
                is not None
                else None
            ),

        "region_driver":
            region_driver,

        "product_driver":
            product_driver
    },

    "regions": {},

    "products": {}
}


# ============================================================
# REGION SECTIONS
# ============================================================

region_names = [
    "Central",
    "East",
    "West",
    "South"
]


for region in region_names:

    region_current = current_df[
        current_df["Region"]
        == region
    ].copy()


    region_prior = prior_df[
        prior_df["Region"]
        == region
    ].copy()


    result = process_section(

        region,

        region_current,

        region_prior,

        region_driver,

        7_000
    )


    output[
        "regions"
    ][region] = result


    print(
        f"\n{region}"
    )

    print(
        f"  Driver: "
        f"{region_driver}"
    )

    print(
        f"  Variance: "
        f"${result['variance']:,.0f}"
    )

    print(
        f"  Material drivers: "
        f"{len(result['drivers'])}"
    )


# ============================================================
# PRODUCT SECTIONS
# ============================================================

product_names = [
    "Furniture",
    "Office Supplies",
    "Technology"
]


for category in product_names:

    category_current = current_df[
        current_df["Category"]
        == category
    ].copy()


    category_prior = prior_df[
        prior_df["Category"]
        == category
    ].copy()


    result = process_section(

        category,

        category_current,

        category_prior,

        product_driver,

        7_000
    )


    output[
        "products"
    ][category] = result


    print(
        f"\n{category}"
    )

    print(
        f"  Driver: "
        f"{product_driver}"
    )

    print(
        f"  Variance: "
        f"${result['variance']:,.0f}"
    )

    print(
        f"  Material drivers: "
        f"{len(result['drivers'])}"
    )


# ============================================================
# TOTAL DRIVER ANALYSIS
# ============================================================

total_region_drivers = calculate_drivers(
    current_df,
    prior_df,
    region_driver,
    10_000
)


total_product_drivers = calculate_drivers(
    current_df,
    prior_df,
    product_driver,
    10_000
)


output["total_region_analysis"] = {

    "dimension":
        region_driver,

    "drivers":
        total_region_drivers[
            "drivers"
        ],

    "other_variance":
        total_region_drivers[
            "other_variance"
        ]
}


output["total_product_analysis"] = {

    "dimension":
        product_driver,

    "drivers":
        total_product_drivers[
            "drivers"
        ],

    "other_variance":
        total_product_drivers[
            "other_variance"
        ]
}


# ============================================================
# SAVE JSON
# ============================================================

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        output,
        f,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# COMPLETE
# ============================================================

print("\n")
print("=" * 70)
print("SCRIPT 11 COMPLETE")
print("=" * 70)

print(
    f"\nOutput:"
)

print(
    OUTPUT_FILE
)

print(
    "\nRegion sections processed: 4"
)

print(
    "Product sections processed: 3"
)

print(
    "\nNext step: Script 12"
)