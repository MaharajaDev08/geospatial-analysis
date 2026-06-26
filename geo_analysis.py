import pandas as pd
import folium
import plotly.express as px

# Data
data = {
    'Region': ['Chennai', 'Coimbatore', 'Madurai', 'Tiruchirappalli', 'Salem',
                'Tirunelveli', 'Erode', 'Vellore', 'Thoothukudi', 'Tiruppur'],
    'Latitude': [13.08, 11.02, 9.93, 10.79, 11.66, 8.73, 11.34, 12.92, 8.76, 11.10],
    'Longitude': [80.27, 76.96, 78.12, 78.70, 78.15, 77.70, 77.72, 79.13, 78.13, 77.34],
    'Sales': [95000, 72000, 68000, 54000, 48000, 42000, 35000, 38000, 30000, 44000],
    'Demand_Score': [92, 85, 88, 80, 78, 82, 77, 75, 79, 83],
    'Num_Stores': [8, 3, 2, 2, 1, 1, 1, 1, 1, 2]
}

df = pd.DataFrame(data)

# Flag opportunity zones
df['Opportunity'] = df.apply(
    lambda r: 'Expand Here' if r['Demand_Score'] >= 78 and r['Num_Stores'] <= 2 else 'Covered', axis=1)

# Chart 1: Sales by Region
fig1 = px.bar(df, x='Region', y='Sales', color='Opportunity',
              title='Sales by Region',
              color_discrete_map={'Expand Here': 'red', 'Covered': 'green'})
fig1.write_html("sales_chart.html")

# Chart 2: Demand vs Stores
fig2 = px.scatter(df, x='Num_Stores', y='Demand_Score', text='Region',
                  color='Opportunity', size='Sales',
                  title='Demand Score vs Number of Stores',
                  color_discrete_map={'Expand Here': 'red', 'Covered': 'green'})
fig2.write_html("demand_vs_stores.html")

# Print opportunity zones
print("\n=== TOP EXPANSION OPPORTUNITIES ===")
opportunities = df[df['Opportunity'] == 'Expand Here']
print(opportunities[['Region', 'Sales', 'Demand_Score', 'Num_Stores']])

print("\nAll files saved!")