import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("Social Media Engagement Dataset.csv")

print("Dataset Loaded Successfully")
print(df.head())
print(df.info())

# -------------------------------
# Data Cleaning & Feature Engineering
# -------------------------------
df["timestamp"] = pd.to_datetime(df["timestamp"])

df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day_name()
df["month"] = df["timestamp"].dt.month

df["hashtags"] = df["hashtags"].fillna("None")
df["mentions"] = df["mentions"].fillna("None")

# -------------------------------
# Create Total Engagement Column
# -------------------------------
df["total_engagement"] = (
    df["likes_count"] +
    df["comments_count"] +
    df["shares_count"]
)

# -------------------------------
# 1️⃣ Engagement by Hour
# -------------------------------
plt.figure()
sns.barplot(x="hour", y="total_engagement", data=df)
plt.title("Engagement by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Total Engagement")
plt.show()

# -------------------------------
# 2️⃣ Platform-wise Engagement
# -------------------------------
plt.figure()
sns.barplot(x="platform", y="total_engagement", data=df)
plt.title("Platform-wise Engagement")
plt.xlabel("Platform")
plt.ylabel("Total Engagement")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 3️⃣ Content Category Performance
# (REPLACEMENT for content_type ❌)
# -------------------------------
plt.figure()
sns.barplot(x="topic_category", y="total_engagement", data=df)
plt.title("Content Category vs Engagement")
plt.xlabel("Content Category")
plt.ylabel("Total Engagement")
plt.xticks(rotation=45)
plt.show()

# -------------------------------
# 4️⃣ Sentiment vs Engagement
# -------------------------------
plt.figure()
sns.boxplot(x="sentiment_label", y="total_engagement", data=df)
plt.title("Sentiment vs Engagement")
plt.xlabel("Sentiment")
plt.ylabel("Total Engagement")
plt.show()

# -------------------------------
# 5️⃣ Top 10 Hashtags Analysis
# -------------------------------
hashtags = df["hashtags"].str.split(",")
all_hashtags = [
    tag.strip()
    for sublist in hashtags
    for tag in sublist
    if tag.strip().lower() != "none"
]

top_hashtags = Counter(all_hashtags).most_common(10)
hashtags_df = pd.DataFrame(top_hashtags, columns=["Hashtag", "Count"])

plt.figure()
sns.barplot(x="Count", y="Hashtag", data=hashtags_df)
plt.title("Top 10 Hashtags Used")
plt.xlabel("Count")
plt.ylabel("Hashtag")
plt.show()

print("Analysis Completed Successfully ✅")
