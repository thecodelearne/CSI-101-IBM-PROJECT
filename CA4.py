import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# STEP 1: DATA LOADING
# ==========================================


df = pd.read_csv('netflix_titles.csv')


print(df.head())

# ==========================================
# STEP 2: DATA MANIPULATION 
# ==========================================

# Insight 1: CONVERTING DURATION TO MINUTES
# WE ONLY WANT MOVIES FOR THIS INSIGHT
movies_df = df[df['type'] == 'Movie'].copy()
movies_df['duration_min'] = movies_df['duration'].str.replace(' min', '').astype(float)

# Insight 2: Action vs Drama
# wiht the help of lambda function, we create two new columns 'is_action' and 'is_drama' 
df['is_action'] = df['listed_in'].apply(lambda x: 1 if 'Action' in x else 0)
df['is_drama'] = df['listed_in'].apply(lambda x: 1 if 'Dramas' in x else 0)

# ==========================================
# STEP 3: VISUALIZATION 
# ==========================================


sns.set_style("darkgrid")
plt.figure(figsize=(15, 10)) # Canvas Size

# --- Graph 1: Attention Span (Movies Duration over Years) ---
plt.subplot(2, 2, 1) # 2x2 grid 
# Groupby karke har saal ka average nikal rahe hain
duration_trend = movies_df.groupby('release_year')['duration_min'].mean()
sns.lineplot(x=duration_trend.index, y=duration_trend.values, marker='o', color='red')
plt.title('Are Movies Getting Shorter? (Attention Span)', fontsize=12)
plt.ylabel('Average Duration (Minutes)')

# --- Graph 2: Genre War (Action vs Drama) ---
plt.subplot(2, 2, 2)

genre_trend = df.groupby('release_year')[['is_action', 'is_drama']].sum()
plt.plot(genre_trend.index, genre_trend['is_action'], label='Action', color='blue')
plt.plot(genre_trend.index, genre_trend['is_drama'], label='Drama', color='green')
plt.title('Genre Trends: Action vs Drama', fontsize=12)
plt.legend()

# --- Graph 3: Content Volume (Filtered for recent years) ---
plt.subplot(2, 2, 3)

# FILTER LOGIC: we are focusing on last 15 years
recent_data = df[df['release_year'] >= 2008] 


sns.countplot(x='release_year', data=recent_data, hue='release_year', palette='Reds', legend=False)

plt.title('Content Volume Trend (Last 15 Years)', fontsize=12)
plt.xticks(rotation=45) 
plt.xlabel("Release Year")
plt.ylabel("Number of Movies/Shows")

# --- Graph 4: Global Shift (Top Countries) ---
plt.subplot(2, 2, 4)
top_countries = df['country'].value_counts().head(5) # Top 5 desh
plt.pie(top_countries, labels=top_countries.index, autopct='%1.1f%%', colors=sns.color_palette('pastel'))
plt.title('Top 5 Content Producing Countries', fontsize=12)

# Final Show
plt.tight_layout()
plt.show()