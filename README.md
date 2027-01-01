# India EV Car Market Analytics

![EV Dashboard](dashboard2.png)


End-to-end data pipeline and dashboard analysing electric car registrations in India (2013-2026), built from VAHAN data.

## Key findings
- Registrations grew from 686 in 2015 to 353,244 in 2026.
- Mahindra held 91.4% share in 2015; Tata took the lead in 2019 and peaked at 82% in 2022.
- In 2026 the top 3 brands (Tata 40.4%, Mahindra 23.4%, MG 18.8%) control 82.6% of the market.
- VinFast entered the top 5 in 2026, ahead of Kia, BYD and Hyundai.

## Pipeline
- **Bronze:** raw VAHAN maker-wise exports in `data/bronze/`
- **Silver:** cleaned maker names mapped to brands (`src/clean_makers.py`)
- **Gold:** market share, rank, YoY growth and cumulative registrations (`src/build_gold.py`)
- **Charts:** matplotlib visuals in `outputs/charts/` (`src/make_charts.py`)
- **Dashboard:** Streamlit app with year selector (`app.py`)
- Power BI: 2-page dashboard with DAX measures for market share and brand rank (powerbi/EV_Dashboard.pbix)

## Run it
```bash
pip install -r requirements.txt
python src/clean_makers.py
python src/build_gold.py
python src/make_charts.py
streamlit run app.py
```

## Tech stack
Python, pandas, matplotlib, Altair, Streamlit, Parquet, Power BI, DAX