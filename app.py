import streamlit as st
import pandas as pd
import plotly.express as px

# Load the vehicle advertisement dataset
df = pd.read_csv('vehicles_us.csv')

# Create the dashboard header
st.header('US Vehicle Advertisement Dashboard')

# Create a histogram of vehicle listing duration
fig = px.histogram(df, x='days_listed',
                   title='Distribution of Vehicle Listing Duration',
                   labels={'days_listed': 'Days Listed'})

st.plotly_chart(fig)

# Create a scatterplot of vehicle prices by model year
fig = px.scatter(df.dropna(subset=['model_year']),
                 x='model_year', y='price',
                 title='Vehicle Price by Model Year',
                 labels={'model_year': 'Model Year',
                         'price': 'Price ($)'},
                 opacity=0.3, range_y=[0, 60000])

st.plotly_chart(fig)

# Add a checkbox to display an additional histogram
if st.checkbox('Show vehicle prices by fuel type'):
    fig = px.histogram(df, x='price', color='fuel',
                       title='Vehicle Price Distribution by Fuel Type',
                       labels={'price': 'Price ($)', 'fuel': 'Fuel Type'},
                       barmode='overlay', opacity=0.6,
                       range_x=[0, 60000])
    st.plotly_chart(fig)