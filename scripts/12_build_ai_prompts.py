import json
from pathlib import Path


# ============================================================
# 1. FILE PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "output"
    / "variance_analysis.json"
)

OUTPUT_FILE = (
    BASE_DIR
    / "output"
    / "ai_revenue_commentary.json"
)


# ============================================================
# 2. START
# ============================================================

print("=" * 80)
print("AI REVENUE COMMENTARY - SCRIPT 12")
print("=" * 80)

print(f"\nReading:")
print(INPUT_FILE)


# ============================================================
# 3. CHECK INPUT
# ============================================================

if not INPUT_FILE.exists():

    raise FileNotFoundError(
        f"\nScript 11 output not found:\n"
        f"{INPUT_FILE}\n\n"
        f"Run 11_variance_decomposition.py first."
    )


# ============================================================
# 4. LOAD SCRIPT 11 OUTPUT
# ============================================================

with open(
    INPUT_FILE,
    "r",
    encoding="utf-8"
) as f:

    analysis = json.load(f)


# ============================================================
# 5. VALIDATE STRUCTURE
# ============================================================

required_keys = [

    "metadata",
    "regions",
    "products",
    "total_region_analysis",
    "total_product_analysis"

]

for key in required_keys:

    if key not in analysis:

        raise ValueError(
            f"variance_analysis.json is missing "
            f"'{key}'."
        )


# ============================================================
# 6. SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """

You are an FP&A analyst writing concise management commentary.

Your task is to describe REVENUE performance using ONLY the
financial information supplied in the user prompt.

Rules:

1. Focus ONLY on Revenue.
2. Do not mention Orders or AOV.
3. Do not invent causes, explanations, business events or drivers.
4. Do not introduce numbers that are not supplied.
5. State whether revenue increased or decreased.
6. State the absolute revenue variance.
7. State the percentage variance when supplied.
8. Mention the most material positive drivers.
9. Mention material negative drivers where relevant.
10. Mention Other only when material or useful.
11. Use driver names exactly as supplied.
12. Keep the commentary concise and suitable for an FP&A
    management report.
13. Do not use bullet points.
14. Return ONE paragraph only.
15. Do not speculate about causes.
16. Do not use phrases such as "may be due to", "possibly",
    "likely caused by", or similar unsupported explanations.
17. Describe WHAT happened in the numbers, not WHY it happened.

"""


# ============================================================
# 7. MONEY FORMAT
# ============================================================

def format_money(value):

    value = float(value)

    if value < 0:

        return f"-${abs(value):,.0f}"

    return f"${value:,.0f}"


# ============================================================
# 8. PERCENTAGE FORMAT
# ============================================================

def format_percentage(value):

    if value is None:

        return "N/A"

    return f"{float(value):.1%}"


# ============================================================
# 9. DRIVER TEXT
# ============================================================

def build_driver_text(drivers):

    if not drivers:

        return "None"


    lines = []

    for driver in drivers:

        name = driver["driver"]

        variance = driver["variance"]

        lines.append(
            f"{name}: "
            f"{format_money(variance)}"
        )


    return "\n".join(lines)


# ============================================================
# 10. BUILD STANDARD SECTION PROMPT
# ============================================================

def build_section_prompt(
    section_name,
    section_data,
    reporting_period
):

    current_revenue = (
        section_data[
            "current_revenue"
        ]
    )

    prior_revenue = (
        section_data[
            "prior_revenue"
        ]
    )

    variance = (
        section_data[
            "variance"
        ]
    )

    growth = (
        section_data[
            "growth"
        ]
    )

    dimension = (
        section_data[
            "dimension"
        ]
    )

    drivers = (
        section_data[
            "drivers"
        ]
    )

    positive_drivers = []

    negative_drivers = []


    for driver in drivers:

        if driver["variance"] > 0:

            positive_drivers.append(
                driver
            )

        elif driver["variance"] < 0:

            negative_drivers.append(
                driver
            )


    other_variance = (
        section_data[
            "other_variance"
        ]
    )


    if variance > 0:

        direction = "increased"

    elif variance < 0:

        direction = "decreased"

    else:

        direction = "was unchanged"


    prompt = f"""

Write ONE concise FP&A management commentary paragraph.

Reporting period:
{reporting_period}

Section:
{section_name}

Revenue decomposition:
{dimension}

Current YTD Revenue:
{format_money(current_revenue)}

Prior YTD Revenue:
{format_money(prior_revenue)}

Revenue Variance:
{format_money(variance)}

Revenue Variance %:
{format_percentage(growth)}

Revenue Direction:
{direction}

Positive Revenue Drivers:
{build_driver_text(positive_drivers)}

Negative Revenue Drivers:
{build_driver_text(negative_drivers)}

Other Revenue Variance:
{format_money(other_variance)}

The commentary must:

- state the revenue direction
- state the absolute variance
- state the percentage variance
- identify the most material positive drivers
- identify material negative drivers where relevant
- mention Other only if useful

Do NOT explain the causes of the movements.

Use only the financial information supplied above.

"""


    return prompt.strip()


# ============================================================
# 11. BUILD TOTAL PROMPT
# ============================================================

def build_total_prompt(
    section_name,
    dimension,
    drivers,
    total_revenue,
    prior_revenue,
    total_variance,
    total_growth,
    reporting_period
):

    positive_drivers = []

    negative_drivers = []


    for driver in drivers:

        if driver["variance"] > 0:

            positive_drivers.append(
                driver
            )

        elif driver["variance"] < 0:

            negative_drivers.append(
                driver
            )


    if total_variance > 0:

        direction = "increased"

    elif total_variance < 0:

        direction = "decreased"

    else:

        direction = "was unchanged"


    prompt = f"""

Write ONE concise FP&A management commentary paragraph.

Reporting period:
{reporting_period}

Section:
{section_name}

Revenue decomposition:
{dimension}

Current YTD Revenue:
{format_money(total_revenue)}

Prior YTD Revenue:
{format_money(prior_revenue)}

Revenue Variance:
{format_money(total_variance)}

Revenue Variance %:
{format_percentage(total_growth)}

Revenue Direction:
{direction}

Positive Revenue Drivers:
{build_driver_text(positive_drivers)}

Negative Revenue Drivers:
{build_driver_text(negative_drivers)}

The commentary must:

- state the revenue direction
- state the absolute variance
- state the percentage variance
- identify the most material positive drivers
- identify material negative drivers where relevant

Do NOT explain the causes of the movements.

Use only the financial information supplied above.

"""


    return prompt.strip()


# ============================================================
# 12. REPORTING PERIOD
# ============================================================

metadata = analysis[
    "metadata"
]

reporting_period = metadata[
    "reporting_period"
]


# ============================================================
# 13. TOTAL COMPANY METRICS
# ============================================================

current_total = metadata[
    "current_ytd_revenue"
]

prior_total = metadata[
    "prior_ytd_revenue"
]

total_variance = metadata[
    "total_variance"
]

total_growth = metadata[
    "total_growth"
]


# ============================================================
# 14. OUTPUT STRUCTURE
# ============================================================

prompt_output = {

    "metadata": {

        "reporting_period":
            reporting_period,

        "purpose":
            "AI Revenue Commentary",

        "source":
            "variance_analysis.json"

    },

    "system_prompt":
        SYSTEM_PROMPT.strip(),

    "sections": {}

}


# ============================================================
# 15. TOTAL REGIONS
# ============================================================

total_region = analysis[
    "total_region_analysis"
]

prompt_output[
    "sections"
]["Total_Regions"] = {

    "section_type":
        "total_regions",

    "display_cell":
        "F11",

    "decompose_by":
        total_region["dimension"],

    "prompt":
        build_total_prompt(

            "Total Regions",

            total_region["dimension"],

            total_region["drivers"],

            current_total,

            prior_total,

            total_variance,

            total_growth,

            reporting_period
        )
}


# ============================================================
# 16. INDIVIDUAL REGIONS
# ============================================================

region_order = [

    "Central",
    "East",
    "West",
    "South"

]


for region in region_order:

    if region not in analysis[
        "regions"
    ]:

        continue


    section_data = analysis[
        "regions"
    ][region]


    prompt_output[
        "sections"
    ][region] = {

        "section_type":
            "region",

        "display_cell":
            {

                "Central": "F7",
                "East": "F8",
                "West": "F9",
                "South": "F10"

            }[region],

        "decompose_by":
            section_data["dimension"],

        "prompt":
            build_section_prompt(

                region,

                section_data,

                reporting_period
            )
    }


# ============================================================
# 17. TOTAL PRODUCTS
# ============================================================

total_product = analysis[
    "total_product_analysis"
]

prompt_output[
    "sections"
]["Total_Products"] = {

    "section_type":
        "total_products",

    "display_cell":
        "F19",

    "decompose_by":
        total_product["dimension"],

    "prompt":
        build_total_prompt(

            "Total Products",

            total_product["dimension"],

            total_product["drivers"],

            current_total,

            prior_total,

            total_variance,

            total_growth,

            reporting_period
        )
}


# ============================================================
# 18. INDIVIDUAL PRODUCTS
# ============================================================

product_order = [

    "Furniture",
    "Office Supplies",
    "Technology"

]


for product in product_order:

    if product not in analysis[
        "products"
    ]:

        continue


    section_data = analysis[
        "products"
    ][product]


    prompt_output[
        "sections"
    ][product] = {

        "section_type":
            "product",

        "display_cell":
            {

                "Furniture": "F16",
                "Office Supplies": "F17",
                "Technology": "F18"

            }[product],

        "decompose_by":
            section_data["dimension"],

        "prompt":
            build_section_prompt(

                product,

                section_data,

                reporting_period
            )
    }


# ============================================================
# 19. SAVE
# ============================================================

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)


with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        prompt_output,
        f,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# 20. VALIDATION
# ============================================================

print("\n")
print("=" * 80)
print("SCRIPT 12 COMPLETE")
print("=" * 80)

print(
    f"\nReporting period: "
    f"{reporting_period}"
)

print(
    f"Prompts created: "
    f"{len(prompt_output['sections'])}"
)

print("\nSections:")

for section_name, section_data in (
    prompt_output["sections"].items()
):

    print(
        f"  ✓ {section_name}"
        f" → {section_data['display_cell']}"
        f" → {section_data['decompose_by']}"
    )


print(
    f"\nSaved to:\n{OUTPUT_FILE}"
)