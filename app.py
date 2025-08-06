import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("dataset.csv")

# Convert 'Date' to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# App Title
st.title("Stock Price Line Plot by Category & Symbol")

# Category selection
category = st.selectbox("Select a Category", df['Category'].unique())

# Filter based on selected category
filtered_category = df[df['Category'] == category]

# Symbol selection
symbol = st.selectbox("Select a Symbol", filtered_category['Symbol'].unique())

# Filter based on selected symbol
filtered_data = filtered_category[filtered_category['Symbol'] == symbol]

# Plotting
st.subheader(f"Closing Price for {symbol} in {category} Category")

plt.figure(figsize=(15, 8))
sns.lineplot(x=filtered_data['Date'], y=filtered_data['Close'])
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.title(f"{symbol} Closing Price Over Time")
st.pyplot(plt.gcf())
