import pandas as pd
import streamlit as st

# Dashboard title
st.title("Football Quarterback Statistics Dashboard")

# Load CSV data
df = pd.read_csv("players.csv")

# Filter players by team
selectedTeam = st.selectbox(
    "Select a Team",
    ["All Teams"] + df["Team"].unique().tolist()
)

if selectedTeam != "All Teams":
    df = df[df["Team"] == selectedTeam]

# Calculate KPIs
totalPlayers = len(df)
totalYards = df["PassYards"].sum()
totalTD = df["TD"].sum()
totalINT = df["INT"].sum()

# Display KPIs
st.header("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Players", totalPlayers)
col2.metric("Passing Yards", totalYards)
col3.metric("Touchdowns", totalTD)
col4.metric("Interceptions", totalINT)

# Bar chart
st.header("Passing Yards by Player")
st.bar_chart(df.set_index("Player")["PassYards"])

# Scatter chart
st.header("Touchdowns vs. Interceptions")
st.scatter_chart(df, x="INT", y="TD", color="Player")

# Display underlying data
st.header("Player Statistics")
st.dataframe(df)