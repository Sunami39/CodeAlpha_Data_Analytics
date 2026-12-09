
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="CodeAlpha Data Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Data
df = pd.read_csv("books_dataset.csv")

df["Price"] = (
    df["Price"].astype(str)
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.replace(r"[^\d.]", "", regex=True)
)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df = df.dropna(subset=["Price", "Rating"])

# Header
st.title("📊 CodeAlpha Data Analytics Dashboard")
st.caption("CodeAlpha Internship | Books Data Analysis")

st.divider()

# Sidebar Filters
st.sidebar.header("Dashboard Filters")

ratings = st.sidebar.multiselect(
    "Select Book Rating",
    options=sorted(df["Rating"].unique()),
    default=sorted(df["Rating"].unique())
)

search = st.sidebar.text_input("Search Book")

filtered_df = df[df["Rating"].isin(ratings)]

if search:
    filtered_df = filtered_df[
        filtered_df["Title"].str.contains(search, case=False, na=False)
    ]

# Metrics
st.subheader("📈 Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Books", len(filtered_df))
c2.metric("Average Price", f"£{filtered_df['Price'].mean():.2f}" if len(filtered_df) else "N/A")
c3.metric("Highest Price", f"£{filtered_df['Price'].max():.2f}" if len(filtered_df) else "N/A")
c4.metric("Lowest Price", f"£{filtered_df['Price'].min():.2f}" if len(filtered_df) else "N/A")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("⭐ Rating Distribution")
    if not filtered_df.empty:
        fig, ax = plt.subplots()
        filtered_df["Rating"].value_counts().reindex(
            ["One", "Two", "Three", "Four", "Five"]
        ).dropna().plot(kind="bar", ax=ax)
        ax.set_xlabel("Rating")
        ax.set_ylabel("Number of Books")
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("No books match the selected filters.")

with right:
    st.subheader("💰 Price Distribution")
    if not filtered_df.empty:
        fig, ax = plt.subplots()
        filtered_df["Price"].plot(kind="hist", bins=10, ax=ax)
        ax.set_xlabel("Price (£)")
        ax.set_ylabel("Number of Books")
        st.pyplot(fig)
        plt.close(fig)
    else:
        st.info("No books match the selected filters.")

st.divider()

# Expensive Books
st.subheader("🏆 Top 5 Most Expensive Books")
if not filtered_df.empty:
    top_books = filtered_df.nlargest(5, "Price")[["Title", "Price", "Rating"]]
    st.dataframe(top_books, use_container_width=True)

# Complete Dataset
st.subheader("📚 Books Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Download
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv,
    file_name="books_dataset.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")

# SENTIMENT ANALYSIS

st.divider()
st.header("😊 Sentiment Analysis")

try:
    sentiment_df = pd.read_csv("sentiment_results.csv")

    st.subheader("Sentiment Overview")

    sentiment_counts = sentiment_df["Sentiment"].value_counts()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Positive Reviews",
        int(sentiment_counts.get("Positive", 0))
    )

    col2.metric(
        "Negative Reviews",
        int(sentiment_counts.get("Negative", 0))
    )

    col3.metric(
        "Neutral Reviews",
        int(sentiment_counts.get("Neutral", 0))
    )

    st.subheader("Sentiment Distribution")

    fig, ax = plt.subplots()
    sentiment_counts.plot(kind="bar", ax=ax)
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Number of Reviews")
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Review Details")
    st.dataframe(sentiment_df, use_container_width=True)

except FileNotFoundError:
    st.warning("sentiment_results.csv file not found.")


# EDA ANALYSIS

st.divider()
st.header("📊 Exploratory Data Analysis")

st.subheader("Price Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Mean Price", f"£{df['Price'].mean():.2f}")
col2.metric("Median Price", f"£{df['Price'].median():.2f}")
col3.metric("Minimum Price", f"£{df['Price'].min():.2f}")
col4.metric("Maximum Price", f"£{df['Price'].max():.2f}")

st.subheader("Rating-wise Average Price")

rating_price = df.groupby("Rating")["Price"].mean()

fig, ax = plt.subplots()
rating_price.plot(kind="bar", ax=ax)
ax.set_xlabel("Rating")
ax.set_ylabel("Average Price (£)")
st.pyplot(fig)
plt.close(fig)

st.subheader("Dataset Information")

st.write("Total Rows:", df.shape[0])
st.write("Total Columns:", df.shape[1])
st.write("Duplicate Rows:", df.duplicated().sum())
st.write("Missing Values:", int(df.isnull().sum().sum()))

st.success("EDA Analysis Completed!")
