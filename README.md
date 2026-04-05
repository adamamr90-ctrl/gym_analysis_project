# Gym Analysis Project 🏋️‍♂️

## Overview
This project analyzes the Egyptian sportswear market using Python (Pandas + Matplotlib).
It includes descriptive statistics, category analysis, brand analysis, and visualizations.

## Features
- Summary statistics of product prices.
- Category-level analysis (counts, mean prices, bar chart, box plot).
- Brand-level analysis (market share pie chart, stacked bar chart).
- Exported results to Excel, CSV, and PNG visualizations.

## Repository Structure
- `data/` → raw dataset (gymfit.xlsx).
- `script/` → Python code (test.py).
- `output/` → CSV files, Excel report, and PNG charts.

## Visualizations
### Number of Products per Category
![Category Counts](output/category_counts.png)

### Price Distribution by Category
![Category Boxplot](output/category_boxplot.png)

### Market Share by Brand
![Brand Pie Chart](output/brand_piechart.png)

### Local vs International Products per Category
![Origin Stacked Bar](output/origin_stackedbar.png)

## Insights
- Local brands dominate in certain categories (e.g., Tops).
- International brands hold premium pricing in categories like Hoodies.
- Market share distribution shows opportunities for local expansion.

## How to Run
```bash
pip install pandas matplotlib
python script/test.py

