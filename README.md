# End-to-End Sales Analysis

Complete sales analysis pipeline covering synthetic data generation through feature engineering, including data cleaning, enrichment, and dashboard visualization.

## Description

This project implements a typical data analysis workflow for sales: it generates synthetic sales data for Spain, performs exploration and cleaning, adds business metrics and feature engineering. The resulting data is ready for advanced analysis and executive dashboards.

## Project Structure

```
end-to-end-sales-analysis/
├── data/
│   ├── raw/                    # Raw generated data
│   ├── cleaned/                # Cleaned data
│   ├── enhanced/               # Data enriched with new metrics
│   ├── formatted/              # Formatted data
│   └── feature_engineering/    # Data with derived features
├── python/
│   ├── generate_data.py        # Synthetic data generation
│   ├── eda_before_data_cleaning.py  # Exploratory analysis
│   ├── data_cleaning.py        # Data cleaning
│   ├── data_enhancement.py     # Enrichment with new columns
│   ├── data_formatting.py      # Formatting and normalization
│   └── feature_engineering.py  # Feature engineering
├── reports/                    # PDF files with project reports
├── dashboards/                 # Power BI file and dashboard PDFs
│   ├── *.pbix                 # Power BI dashboard file
│   └── *.pdf                  # Individual dashboard PDFs + all-in-one PDF
└── README.md
```

## Reports & Dashboards

- **reports/**: Contains PDF files with the project reports documenting the analysis process and findings.
- **dashboards/**: Contains the Power BI file (`.pbix`) for interactive dashboards, plus PDF exports—one PDF per dashboard and one combined PDF with all dashboards.

## Data Pipeline

| Step | Script | Description |
|------|--------|-------------|
| 1 | `generate_data.py` | Generates 1,000 synthetic sales records with Spanish cities, categories, products, and missing values to simulate real data |
| 2 | `eda_before_data_cleaning.py` | Exploratory analysis: structure, missing values, duplicates, distributions, and logical consistency |
| 3 | `data_cleaning.py` | Imputes missing values with appropriate strategies (median by group, default values, etc.) |
| 4 | `data_enhancement.py` | Adds profitability metrics, customer segmentation, marketing channels, ROI, delivery times, and return flags |
| 5 | `data_formatting.py` | Formats dates (YYYY-MM-DD), normalizes types and categorical columns |
| 6 | `feature_engineering.py` | Creates temporal, loyalty, margin, and shipping efficiency features |

## Generated Data

- **Cities**: Madrid, Barcelona, Valencia, Seville, Bilbao, Zaragoza, Malaga
- **Categories**: Electronics, Home, Clothing, Accessories, Education, Gaming
- **Payment methods**: Card, Cash, Bank Transfer, PayPal

## Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib
- openpyxl (for Excel export)

## Installation

```bash
pip install pandas numpy matplotlib openpyxl
```

## Usage

Run the scripts in order from the project root:

```bash
# 1. Generate data (creates data/raw/ structure)
python python/generate_data.py

# 2. Exploratory analysis
python python/eda_before_data_cleaning.py

# 3. Cleaning
python python/data_cleaning.py

# 4. Enhancement
python python/data_enhancement.py

# 5. Formatting
python python/data_formatting.py

# 6. Feature engineering
python python/feature_engineering.py
```

> **Note**: Each script expects to find data at the indicated path (e.g. `data/raw/sales_1000.csv`). Make sure to run from the project root directory.

## Generated Features

- **Temporal**: day of week, month, quarter, weekend flag
- **Customer**: loyalty segment (Loyal/Regular), order count
- **Profitability**: margin tier (Low/Medium/High)
- **Operational**: shipping cost vs. total ratio, shipping efficiency

## License

This project is available for educational and demonstration purposes.
