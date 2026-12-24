import json
from pathlib import Path

from openpyxl import load_workbook
from openai import OpenAI


# ============================================================
# 1. FILE PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

PROMPT_FILE = (
    BASE_DIR
    / "output"
    / "ai_revenue_commentary.json"
)

OUTPUT_FILE = (
    BASE_DIR
    / "output"
    / "final_revenue_commentary.json"
)

WORKBOOK_FILE = (
    BASE_DIR
    / "output"
    / "FP&A_Sales_Model with AI Commentary BASE.xlsx"
)


# ============================================================
# 2. START
# ============================================================

print("=" * 80)
print("AI REVENUE COMMENTARY - SCRIPT 13")
print("=" * 80)


# ============================================================
# 3. CHECK FILES
# ============================================================

print(f"\nPrompt file:")
print(PROMPT_FILE)

if not PROMPT_FILE.exists():
    raise FileNotFoundError(
        f"\nPrompt file not found:\n{PROMPT_FILE}\n\n"
        "Run 12_build_ai_prompts.py first."
    )


print(f"\nWorkbook:")
print(WORKBOOK_FILE)

if not WORKBOOK_FILE.exists():
    raise FileNotFoundError(
        f"\nWorkbook not found:\n{WORKBOOK_FILE}"
    )


# ============================================================
# 4. LOAD PROMPTS
# ============================================================

with open(
    PROMPT_FILE,
    "r",
    encoding="utf-8"
) as f:
    prompt_data = json.load(f)


if "sections" not in prompt_data:
    raise ValueError(
        "ai_revenue_commentary.json is missing 'sections'."
    )


if "system_prompt" not in prompt_data:
    raise ValueError(
        "ai_revenue_commentary.json is missing "
        "'system_prompt'."
    )


sections = prompt_data["sections"]


# ============================================================
# 5. CONNECT TO OPENAI
# ============================================================

print("\nConnecting to OpenAI...")

client = OpenAI()

print("OpenAI connection successful.")


# ============================================================
# 6. GENERATE COMMENTARY
# ============================================================

results = {

    "metadata": {

        "reporting_period":
            prompt_data[
                "metadata"
            ][
                "reporting_period"
            ],

        "purpose":
            "AI Revenue Commentary"

    },

    "sections": {}

}


for section_name, section_data in sections.items():

    print(
        f"\nGenerating commentary for "
        f"{section_name}..."
    )


    response = client.responses.create(

        model="gpt-5.6-luna",

        instructions=
            prompt_data[
                "system_prompt"
            ],

        input=
            section_data[
                "prompt"
            ]

    )


    commentary = (
        response
        .output_text
        .strip()
    )


    results[
        "sections"
    ][section_name] = {

        "section_type":
            section_data[
                "section_type"
            ],

        "display_cell":
            section_data[
                "display_cell"
            ],

        "decompose_by":
            section_data[
                "decompose_by"
            ],

        "commentary":
            commentary

    }


    print(
        f"✓ {section_name}"
    )


# ============================================================
# 7. SAVE JSON BACKUP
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
        results,
        f,
        indent=4,
        ensure_ascii=False
    )


print(
    f"\nJSON saved to:\n{OUTPUT_FILE}"
)


# ============================================================
# 8. LOAD WORKBOOK
# ============================================================

print("\nOpening workbook...")

wb = load_workbook(
    WORKBOOK_FILE
)

ws = wb["Revenue KPIs"]


# ============================================================
# 9. WRITE COMMENTARY
# ============================================================

print("\nWriting commentary to Revenue KPIs...")


for section_name, section_data in (
    results["sections"].items()
):

    cell = section_data[
        "display_cell"
    ]

    commentary = section_data[
        "commentary"
    ]


    ws[cell] = commentary


    print(
        f"✓ {section_name} → {cell}"
    )


# ============================================================
# 10. SAVE WORKBOOK
# ============================================================

wb.save(
    WORKBOOK_FILE
)


# ============================================================
# 11. COMPLETE
# ============================================================

print("\n")
print("=" * 80)
print("SCRIPT 13 COMPLETE")
print("=" * 80)

print(
    "\nCommentary written to:"
)

print(
    "Revenue KPIs!F7:F11"
)

print(
    "Revenue KPIs!F16:F19"
)

print(
    f"\nWorkbook saved to:"
)

print(
    WORKBOOK_FILE
)

print(
    f"\nJSON backup:"
)

print(
    OUTPUT_FILE
)