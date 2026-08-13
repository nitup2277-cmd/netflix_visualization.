import streamlit as st
import pandas as pd
import plotly.express as px

# Set page title and theme
st.set_page_config(page_title="Netflix Content Dashboard", page_icon="🎬", layout="wide")

st.title("🎬 Netflix Content Analysis & Visualization")
st.markdown("An interactive analysis of Netflix movies and TV shows.")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv('netflix_titles.csv')
    df['year_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce').dt.year
    return df

df = load_data()

# Sidebar filter
st.sidebar.header("Filter Content")
selected_type = st.sidebar.multiselect("Select Content Type", options=df['type'].unique(), default=df['type'].unique())

filtered_df = df[df['type'].isin(selected_type)]

# Row 1: Key Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Titles", len(filtered_df))
col2.metric("Total Movies", len(filtered_df[filtered_df['type'] == 'Movie']))
col3.metric("Total TV Shows", len(filtered_df[filtered_df['type'] == 'TV Show']))

st.divider()

# Row 2: Charts Side-by-Side
c1, c2 = st.columns(2)

with c1:
    st.subheader("Content Type Distribution")
    type_counts = filtered_df['type'].value_counts().reset_index()
    fig1 = px.pie(type_counts, values='count', names='type', color_discrete_sequence=['#E50914', '#221F1F'])
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Top 10 Producing Countries")
    top_countries = filtered_df['country'].value_counts().head(10).reset_index()
    fig2 = px.bar(top_countries, x='count', y='country', orientation='h', color_discrete_sequence=['#E50914'])
    fig2.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig2, use_container_width=True)

# Row 3: Growth Trend
st.subheader("Content Added Per Year")
yearly_trend = filtered_df.groupby(['year_added', 'type']).size().reset_index(name='count')
fig3 = px.line(yearly_trend, x='year_added', y='count', color='type', color_discrete_map={'Movie': '#E50914', 'TV Show': '#000000'})
st.plotly_chart(fig3, use_container_width=True)