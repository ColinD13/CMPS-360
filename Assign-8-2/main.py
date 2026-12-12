import pandas as pd
import streamlit as st

# title of dashboard
st.title("Football Quarterback Statistics Dashboard")

# load csv information
df = pd.read_csv("players.csv")

# filter the players by their team
selectedTeam = st.selectbox(
    "Select a Team",
    ["All Teams"] + df["Team"].unique().tolist()
)

if selectedTeam != "All Teams":
    df = df[df["Team"] == selectedTeam]

# get the KPIs
totalPlayers = len(df)
totalYards = df["PassYards"].sum()
totalTD = df["TD"].sum()
totalINT = df["INT"].sum()

# display the kpis
st.header("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Players", totalPlayers)
col2.metric("Passing Yards", totalYards)
col3.metric("Touchdowns", totalTD)
col4.metric("Interceptions", totalINT)

# make the bar chart
st.header("Passing Yards by Player")
st.bar_chart(df.set_index("Player")["PassYards"])

# make the scatter chart
st.header("Touchdowns vs. Interceptions")
st.scatter_chart(df, x="INT", y="TD", color="Player")

# display the data
st.header("Player Statistics")
st.dataframe(df)