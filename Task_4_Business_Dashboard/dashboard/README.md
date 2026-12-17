# Interactive dashboard (Streamlit companion)
Run from this folder's parent (`Task_4_Business_Dashboard`):
```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```
The app includes date, region and category filters; KPI cards; monthly trend; product/category/region views; and filtered CSV export. It is an interactive companion dashboard. A native `.pbix` / Tableau workbook must be authored in Power BI Desktop / Tableau because those proprietary desktop formats cannot be reliably generated here. Import `data/sample_sales_data.csv` and use the measures in `powerbi/DAX_measures.txt` to recreate it.
