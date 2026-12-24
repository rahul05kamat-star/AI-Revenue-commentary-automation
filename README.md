FP&A Sales Commentary Automation

Project Overview

A Python-based FP&A automation project that transforms raw sales data into financial KPIs, revenue variance analysis and AI-generated management commentary.

The workflow combines data preparation, financial analysis, Excel-based reporting and OpenAI-powered commentary generation to support faster and more structured management reporting.

Key Capabilities

Sales data preparation and transformation

Revenue analysis by product, region and customer

Financial KPI calculations and reporting

Year-to-date revenue and prior-year comparisons

Revenue variance decomposition

Automated generation of financial commentary using AI

Excel reporting automation

Project Structure

data/ – Input sales dataset

scripts/ – Python scripts for data processing, analysis and reporting

config/ – AI prompts and configuration

output/ – Generated analysis and commentary files

Technologies

Python

Pandas

OpenPyXL

OpenAI API

Microsoft Excel

Setup

Install the required Python packages:

pip install -r requirements.txt

Set your OpenAI API key as an environment variable before running the AI commentary script:

export OPENAI_API_KEY="your_api_key"

Do not hardcode API keys or upload credentials to GitHub.

Project Workflow

Load and prepare the sales dataset.

Generate sales and revenue KPIs.

Analyse revenue performance across business dimensions.

Decompose revenue variances.

Build structured AI prompts from the analysis.

Generate management commentary.

Write the commentary into the Excel reporting workbook.

Outputs

The workflow generates structured JSON analysis, AI-generated financial commentary and Excel-based management reporting outputs.

Disclaimer

This is a portfolio project using synthetic sales data. The outputs are intended to demonstrate FP&A analysis and automation capabilities.
