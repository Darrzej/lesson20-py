import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("file.csv")

st.title("Books Data Dashboard")

stats = {
    "Total Rows": [df.shape[0]],
    "Unique Titles": [df["Name"].nunique()],
    "Average Rating": [round(df["User Rating"].mean(),2)],
    "Average Price": [round(df["Price"].mean(),2)]
}
st.subheader("Summary Statistics")
st.write(pd.DataFrame(stats))

st.subheader("Preview of Data")
st.write(df.head(10))

st.subheader("Top Authors")
top_authors = df["Author"].value_counts().head(8)
st.bar_chart(top_authors)

st.subheader("Top Titles")
top_titles = df["Name"].value_counts().head(8)
st.bar_chart(top_titles)

st.subheader("Genre Distribution")
fig = px.pie(df, names="Genre", title="Genres of Books")
st.plotly_chart(fig)

st.subheader("Books Over the Years")
counts = df.groupby(["Year","Genre"]).size().reset_index(name="count")
fig2 = px.bar(counts, x="Year", y="count", color="Genre")
st.plotly_chart(fig2)

st.subheader("Average Rating per Year")
ratings = df.groupby("Year")["User Rating"].mean().reset_index()
fig3 = px.line(ratings, x="Year", y="User Rating", markers=True)
st.plotly_chart(fig3)

st.subheader("Filter Data")
genre_choice = st.selectbox("Choose Genre", ["All"] + list(df["Genre"].unique()))
author_choice = st.selectbox("Choose Author", ["All"] + list(df["Author"].unique()))

filtered = df.copy()
if genre_choice != "All":
    filtered = filtered[filtered["Genre"] == genre_choice]
if author_choice != "All":
    filtered = filtered[filtered["Author"] == author_choice]

st.write(filtered.head(20))
