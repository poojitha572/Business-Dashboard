# Task 4 — Business Dashboard
## Contents
- `data/sample_sales_data.csv` — 1,800-row synthetic retail-style dataset for demonstration; not real company data.
- `dashboard/app.py` — interactive dashboard with KPI cards, slicers, time-series analysis, product/region views and CSV export.
- `powerbi/DAX_measures.txt` — DAX measures and Power BI build instructions.
- `presentation/Task_4_Dashboard_Summary.pptx` — stakeholder summary presentation.

## Run
```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```
Run the command from this folder. To use Power BI or Tableau, import the CSV and follow the guide. No native `.pbix` or `.twb` file is included; those need to be saved from the relevant desktop application.

## KPI definitions
Sales = sum of transaction sales; Profit = sum of sales less cost; Orders = distinct order IDs; Profit margin = profit / sales; Sales growth = change against the preceding equal-length period in the app.
