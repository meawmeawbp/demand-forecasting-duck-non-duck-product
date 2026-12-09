# Demand Forecasting — Duck vs. Non-Duck Products

Hackathon task from **Super AI Engineer Season 5 (Level 2)**: analyse two years of retail sales and forecast demand for two product groups.

## Approach
- Processed the transaction data with **Polars** for speed on a large dataset.
- Combined 2023 and 2024 sales, then compared the two years.
- Found the best-selling products in each region of Thailand (upper/lower North, upper/lower Northeast, Central, South, …).
- Joined event dates and customer data to build features for forecasting.

## Files
- `max_nonduck.ipynb` — best sellers by region and year
- `noducktraintest.ipynb`, `concat_noduck.ipynb` — train/test preparation
- `costumer.ipynb` — customer data
- `sumfile.py` — combines submission files
- `newplot.png` — sales chart

## Tools
Python · Polars · pandas
