import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Social Media Engagement Analysis",
    layout="wide"
)

st.title("📊 Social Media Engagement Analysis Dashboard")

# -------------------------------
# Load Data
# -------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Social Media Engagement Dataset.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["hour"] = df["timestamp"].dt.hour
    df["day"] = df["timestamp"].dt.day_name()
    df["month"] = df["timestamp"].dt.month

    df["hashtags"] = df["hashtags"].fillna("None")
    df["mentions"] = df["mentions"].fillna("None")

    df["total_engagement"] = (
        df["likes_count"] +
        df["comments_count"] +
        df["shares_count"]
    )
    return df

df = load_data()

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("🔍 Filters")

platforms = st.sidebar.multiselect(
    "Select Platform",
    df["platform"].unique(),
    default=df["platform"].unique()
)

sentiments = st.sidebar.multiselect(
    "Select Sentiment",
    df["sentiment_label"].unique(),
    default=df["sentiment_label"].unique()
)

filtered_df = df[
    (df["platform"].isin(platforms)) &
    (df["sentiment_label"].isin(sentiments))
]

# -------------------------------
# KPI Metrics
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Posts", filtered_df.shape[0])
col2.metric("Total Engagement", int(filtered_df["total_engagement"].sum()))
col3.metric("Avg Engagement", int(filtered_df["total_engagement"].mean()))

# -------------------------------
# Engagement by Hour
# -------------------------------
st.subheader("⏰ Engagement by Hour")
fig1, ax1 = plt.subplots()
sns.barplot(x="hour", y="total_engagement", data=filtered_df, ax=ax1)
ax1.set_title("Engagement by Hour")
st.pyplot(fig1)

# -------------------------------
# Platform-wise Engagement
# -------------------------------
st.subheader("📱 Platform-wise Engagement")
fig2, ax2 = plt.subplots()
sns.barplot(x="platform", y="total_engagement", data=filtered_df, ax=ax2)
ax2.set_title("Platform-wise Engagement")
plt.xticks(rotation=45)
st.pyplot(fig2)

# -------------------------------
# Content Category Performance
# -------------------------------
st.subheader("🧩 Content Category vs Engagement")
fig3, ax3 = plt.subplots()
sns.barplot(x="topic_category", y="total_engagement", data=filtered_df, ax=ax3)
ax3.set_title("Content Category Performance")
plt.xticks(rotation=45)
st.pyplot(fig3)

# -------------------------------
# Sentiment vs Engagement
# -------------------------------
st.subheader("😊 Sentiment vs Engagement")
fig4, ax4 = plt.subplots()
sns.boxplot(x="sentiment_label", y="total_engagement", data=filtered_df, ax=ax4)
ax4.set_title("Sentiment Impact on Engagement")
st.pyplot(fig4)

# -------------------------------
# Top Hashtags
# -------------------------------
st.subheader("🏷 Top 10 Hashtags")

hashtags = filtered_df["hashtags"].str.split(",")
all_hashtags = [
    tag.strip()
    for sublist in hashtags
    for tag in sublist
    if tag.strip().lower() != "none"
]

top_hashtags = Counter(all_hashtags).most_common(10)
hashtags_df = pd.DataFrame(top_hashtags, columns=["Hashtag", "Count"])

fig5, ax5 = plt.subplots()
sns.barplot(x="Count", y="Hashtag", data=hashtags_df, ax=ax5)
ax5.set_title("Top 10 Hashtags")
st.pyplot(fig5)

st.success("✅ Dashboard Loaded Successfully")
