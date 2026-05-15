# COVID-19 Data Analysis

## Overview
Time-series analysis on global COVID-19 data to track case trends, mortality rates, vaccination impact, and wave patterns using interactive Plotly visualizations.

## Dataset
- Source: [Our World in Data — COVID-19](https://github.com/owid/covid-19-data)
- Auto-downloaded from URL in the script
- Fields: cases, deaths, vaccinations, population by country/date

## Analysis Performed
1. Global daily new cases trend
2. Top 10 countries by total cases
3. Country comparison — India, USA, Brazil, UK
4. Mortality rate by continent
5. Vaccination vs new cases (India)
6. COVID-19 wave pattern detection (7-day rolling average)

## Key Insights
- Clear wave patterns visible in all major countries
- Vaccination rollout correlated with reduced case severity
- Mortality rate varies significantly by continent

## Tech Stack
- Python, Pandas, NumPy
- Plotly (interactive charts)
- Matplotlib, Seaborn

## How to Run
```bash
pip install -r requirements.txt
python covid19_analysis.py
```
