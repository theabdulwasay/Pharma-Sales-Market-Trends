# Pharmaceutical Sales & Market Trends Analysis — Data Analytics Portfolio Project

## Overview
This project analyzes 3 years (2023–2025) of simulated pharmaceutical sales data across **6 drug categories** (OTC and prescription) and **5 global regions**, applying commercial/market analytics techniques commonly used by pharma sales, marketing, and business intelligence teams.

> **Note:** The dataset is synthetically generated (see `generate_data.py`) for demonstration purposes. It does not represent a real company's sales figures, but it is built with realistic seasonality, growth, pricing, and promotional effects.

## What This Project Demonstrates
- Time series analysis: trend, seasonality, and residual decomposition (`statsmodels`)
- Time series **forecasting** with Holt-Winters Exponential Smoothing
- Regional & category-level business performance comparison
- **Pareto (80/20) analysis** for revenue concentration
- Correlation analysis and hypothesis testing (marketing spend vs. sales, promotion lift via t-test)
- Data visualization: trend lines, heatmaps, decomposition plots, Pareto charts
- Business-oriented interpretation and recommendations (the kind expected in a commercial analytics role)

## Files
| File | Description |
|---|---|
| `Pharma_Sales_Trends_Analysis.ipynb` | Main analysis notebook (fully executed, with charts and interpretation) |
| `pharma_sales_data.csv` | Synthetic monthly sales dataset (1,080 rows, 9 columns) |
| `generate_data.py` | Script used to generate the synthetic dataset |
| `README.md` | This file |

## Dataset Schema
| Column | Description |
|---|---|
| `month` | Month of record (2023-01 to 2025-12) |
| `region` | North America, Europe, Latin America, Asia Pacific, Middle East & Africa |
| `product_category` | One of 6 drug categories (OTC and Rx) |
| `units_sold` | Units sold that month |
| `unit_price_usd` | Average unit price |
| `revenue_usd` | Total revenue for that category-region-month |
| `marketing_spend_usd` | Marketing spend for that category-region-month |
| `promotion_active` | Whether a promotion ran that month (Yes/No) |
| `competitor_count` | Number of active competitor products in that market |

## Key Findings
1. Revenue grew consistently year over year, led by chronic-disease categories (Diabetes Care, Cardiovascular) despite lower absolute volume than OTC seasonal products.
2. Seasonality is category-specific: Cold & Flu / Allergy show strong seasonal cycles; chronic-care drugs show flat, trend-driven demand.
3. North America and Europe are the largest markets, each with a distinct product category mix.
4. Marketing spend and promotions show a statistically significant positive relationship with sales.
5. A small set of product-region combinations drives ~80% of total revenue (Pareto pattern).
6. A 6-month Holt-Winters forecast projects continued seasonal + trend-driven revenue growth.

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels jupyter
python generate_data.py                     # regenerate the dataset (optional, already included)
jupyter notebook Pharma_Sales_Trends_Analysis.ipynb
```

## Skills Highlighted (for portfolio/resume use)
`Python` · `Pandas` · `NumPy` · `Statsmodels (time series decomposition & forecasting)` · `SciPy (hypothesis testing)` · `Matplotlib/Seaborn` · `Pareto/80-20 Analysis` · `Regional & Category Business Analysis` · `Data Visualization` · `Commercial/Market Analytics`
