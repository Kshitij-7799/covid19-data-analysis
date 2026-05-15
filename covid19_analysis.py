# ============================================================
# COVID-19 Data Analysis
# Author: Kshitij Kumar
# Description: Time-series analysis on global COVID-19 data
# Tools: Python, Pandas, Plotly, Matplotlib
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# ============================================================
# STEP 1: Load Dataset
# ============================================================
# Download from: https://github.com/owid/covid-19-data/tree/master/public/data
# Direct URL:
url = 'https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv'

print("Loading COVID-19 dataset...")
df = pd.read_csv(url, parse_dates=['date'])
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# ============================================================
# STEP 2: Data Cleaning
# ============================================================

# Select key columns
cols = ['iso_code', 'continent', 'location', 'date',
        'total_cases', 'new_cases', 'total_deaths', 'new_deaths',
        'total_vaccinations', 'people_vaccinated', 'population']

df = df[cols].copy()

# Remove aggregate rows (continents, world)
df = df[df['continent'].notna()]

# Fill numeric NAs with 0
num_cols = ['total_cases', 'new_cases', 'total_deaths', 'new_deaths',
            'total_vaccinations', 'people_vaccinated']
df[num_cols] = df[num_cols].fillna(0)

print("\nAfter cleaning shape:", df.shape)

# ============================================================
# STEP 3: Global Overview
# ============================================================

world = df.groupby('date')[['new_cases', 'new_deaths', 'total_vaccinations']].sum().reset_index()

# Global new cases trend
fig1 = px.area(world, x='date', y='new_cases',
               title='Global Daily New COVID-19 Cases',
               labels={'new_cases': 'New Cases', 'date': 'Date'},
               color_discrete_sequence=['#e74c3c'])
fig1.update_layout(template='plotly_white')
fig1.write_html('global_new_cases.html')
fig1.show()

# ============================================================
# STEP 4: Top 10 Countries by Total Cases
# ============================================================

latest = df[df['date'] == df['date'].max()]
top10 = latest.nlargest(10, 'total_cases')[['location', 'total_cases', 'total_deaths', 'population']]
top10['cases_per_million'] = (top10['total_cases'] / top10['population'] * 1e6).round(0)
top10['mortality_rate'] = (top10['total_deaths'] / top10['total_cases'] * 100).round(2)

print("\nTop 10 Countries by Total Cases:")
print(top10.to_string(index=False))

fig2 = px.bar(top10, x='total_cases', y='location', orientation='h',
              title='Top 10 Countries by Total Cases',
              labels={'total_cases': 'Total Cases', 'location': 'Country'},
              color='total_cases', color_continuous_scale='Reds')
fig2.update_layout(template='plotly_white', yaxis={'categoryorder': 'total ascending'})
fig2.write_html('top10_countries.html')
fig2.show()

# ============================================================
# STEP 5: Country-wise Analysis (India, USA, Brazil, UK)
# ============================================================

countries = ['India', 'United States', 'Brazil', 'United Kingdom']
df_countries = df[df['location'].isin(countries)]

fig3 = px.line(df_countries, x='date', y='new_cases', color='location',
               title='Daily New Cases — India vs USA vs Brazil vs UK',
               labels={'new_cases': 'New Cases', 'date': 'Date', 'location': 'Country'})
fig3.update_layout(template='plotly_white')
fig3.write_html('country_comparison.html')
fig3.show()

# ============================================================
# STEP 6: Mortality Rate by Continent
# ============================================================

continent_stats = df.groupby('continent').agg(
    total_cases=('total_cases', 'max'),
    total_deaths=('total_deaths', 'max')
).reset_index()
continent_stats['mortality_rate'] = (continent_stats['total_deaths'] / continent_stats['total_cases'] * 100).round(2)

plt.figure(figsize=(10, 6))
sns.barplot(x='continent', y='mortality_rate', data=continent_stats, palette='muted')
plt.title('COVID-19 Mortality Rate by Continent (%)', fontsize=14)
plt.ylabel('Mortality Rate (%)')
plt.xlabel('Continent')
plt.tight_layout()
plt.savefig('mortality_by_continent.png')
plt.show()

# ============================================================
# STEP 7: Vaccination vs Cases (India)
# ============================================================

india = df[df['location'] == 'India'].copy()

fig4 = make_subplots(specs=[[{"secondary_y": True}]])
fig4.add_trace(go.Scatter(x=india['date'], y=india['new_cases'],
    name='New Cases', line=dict(color='red')), secondary_y=False)
fig4.add_trace(go.Scatter(x=india['date'], y=india['total_vaccinations'],
    name='Total Vaccinations', line=dict(color='green')), secondary_y=True)
fig4.update_layout(title='India — New Cases vs Vaccination Progress',
                   template='plotly_white')
fig4.update_yaxes(title_text='New Cases', secondary_y=False)
fig4.update_yaxes(title_text='Total Vaccinations', secondary_y=True)
fig4.write_html('india_vaccination_vs_cases.html')
fig4.show()

# ============================================================
# STEP 8: Wave Pattern Detection (India)
# ============================================================

india['7day_avg'] = india['new_cases'].rolling(7).mean()

plt.figure(figsize=(14, 6))
plt.plot(india['date'], india['new_cases'], alpha=0.3, color='red', label='Daily Cases')
plt.plot(india['date'], india['7day_avg'], color='darkred', linewidth=2, label='7-Day Average')
plt.fill_between(india['date'], india['7day_avg'], alpha=0.15, color='red')
plt.title('India — COVID-19 Wave Patterns (7-Day Rolling Average)', fontsize=14)
plt.xlabel('Date')
plt.ylabel('New Cases')
plt.legend()
plt.tight_layout()
plt.savefig('india_wave_pattern.png')
plt.show()

print("\nAnalysis complete! Charts saved.")
