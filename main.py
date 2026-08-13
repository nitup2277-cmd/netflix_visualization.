import pandas as pd
import plotly.express as px

print("Loading Netflix dataset...")

# 1. Load the dataset
df = pd.read_csv('netflix_titles.csv')
print(f"Dataset loaded successfully! Total records: {len(df)}\n")

# 2. Chart 1: Movies vs TV Shows (Pie Chart)
type_counts = df['type'].value_counts().reset_index()
fig1 = px.pie(
    type_counts, 
    values='count', 
    names='type', 
    title='Distribution of Content: Movies vs TV Shows',
    color_discrete_sequence=['#E50914', '#221F1F']  # Netflix Red and Black
)
fig1.write_html("1_movies_vs_tvshows.html")
print("Saved Chart 1: 1_movies_vs_tvshows.html")

# 3. Chart 2: Top 10 Countries Producing Content (Bar Chart)
top_countries = df['country'].value_counts().head(10).reset_index()
fig2 = px.bar(
    top_countries, 
    x='count', 
    y='country', 
    orientation='h',
    title='Top 10 Countries by Netflix Content',
    color_discrete_sequence=['#E50914']
)
fig2.update_layout(yaxis={'categoryorder': 'total ascending'})
fig2.write_html("2_top_10_countries.html")
print("Saved Chart 2: 2_top_10_countries.html")

# 4. Chart 3: Content Added Over Time (Line Chart)
# Drop missing dates and extract year
df_clean = df.dropna(subset=['date_added']).copy()
df_clean['year_added'] = pd.to_datetime(df_clean['date_added'].str.strip()).dt.year

yearly_trend = df_clean.groupby(['year_added', 'type']).size().reset_index(name='count')
fig3 = px.line(
    yearly_trend, 
    x='year_added', 
    y='count', 
    color='type',
    title='Netflix Content Added Per Year',
    color_discrete_map={'Movie': '#E50914', 'TV Show': '#000000'}
)
fig3.write_html("3_content_added_per_year.html")
print("Saved Chart 3: 3_content_added_per_year.html")

print("\nDone! Open the generated .html files in your web browser to view the interactive charts.")