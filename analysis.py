# %% [markdown]
# # Primetrade.ai Data Science Intern Assignment
# 
# ## Part A: Data Preparation

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")

# 1. Load datasets
print("Loading datasets...")
fg_df = pd.read_excel('fear_greed_index.xlsx')
hd_df = pd.read_excel('historical_data.xlsx')

# %% [markdown]
# ### Documenting Data Properties

# %%
# 2. Document shapes, missing values, and duplicates
print("--- Fear/Greed Index ---")
print(f"Shape: {fg_df.shape}")
print(f"Missing Values:\n{fg_df.isnull().sum()}")
print(f"Duplicates: {fg_df.duplicated().sum()}")

print("\n--- Historical Data ---")
print(f"Shape: {hd_df.shape}")
print(f"Missing Values:\n{hd_df.isnull().sum()}")
print(f"Duplicates: {hd_df.duplicated().sum()}")

# Drop duplicates if any
fg_df.drop_duplicates(inplace=True)
hd_df.drop_duplicates(inplace=True)

# %% [markdown]
# ### Data Alignment and Cleaning

# %%
# Convert timestamps and align by date
fg_df['Date'] = pd.to_datetime(fg_df['date']).dt.date
hd_df['Date'] = pd.to_datetime(hd_df['Timestamp IST']).dt.date

# Simplify classification into 'Fear' and 'Greed'
fg_df['Sentiment'] = fg_df['classification'].apply(lambda x: 'Fear' if 'Fear' in str(x) else ('Greed' if 'Greed' in str(x) else 'Neutral'))

# Merge historical data with sentiment
df = pd.merge(hd_df, fg_df[['Date', 'Sentiment']], on='Date', how='inner')

# Filter out 'Neutral' if it exists to strictly compare Fear vs Greed
df = df[df['Sentiment'].isin(['Fear', 'Greed'])]

print(f"\nMerged data shape: {df.shape}")

# %% [markdown]
# ### Key Metrics Creation

# %%
df['Is_Win'] = df['Closed PnL'] > 0
df['Is_Loss'] = df['Closed PnL'] < 0

# Daily metrics per account
daily_account_metrics = df.groupby(['Account', 'Date', 'Sentiment']).agg(
    Daily_PnL=('Closed PnL', 'sum'),
    Num_Trades=('Timestamp', 'count'),
    Avg_Trade_Size=('Size USD', 'mean'),
    Wins=('Is_Win', 'sum'),
    Losses=('Is_Loss', 'sum'),
    Longs=('Direction', lambda x: (x == 'Long').sum()),
    Shorts=('Direction', lambda x: (x == 'Short').sum())
).reset_index()

daily_account_metrics['Win_Rate'] = daily_account_metrics['Wins'] / (daily_account_metrics['Wins'] + daily_account_metrics['Losses']).replace(0, np.nan)
daily_account_metrics['Long_Short_Ratio'] = daily_account_metrics['Longs'] / daily_account_metrics['Shorts'].replace(0, np.nan)

# %% [markdown]
# ## Part B: Analysis

# %% [markdown]
# ### 1. Performance Differences: Fear vs Greed

# %%
# Compare PnL between Fear and Greed
pnl_by_sentiment = daily_account_metrics.groupby('Sentiment')['Daily_PnL'].agg(['mean', 'median', 'sum']).reset_index()
print("\nDaily PnL by Sentiment:")
print(pnl_by_sentiment)

# Compare Win Rate
win_rate_by_sentiment = daily_account_metrics.groupby('Sentiment')['Win_Rate'].mean().reset_index()
print("\nWin Rate by Sentiment:")
print(win_rate_by_sentiment)

plt.figure(figsize=(10, 5))
sns.boxplot(data=daily_account_metrics, x='Sentiment', y='Daily_PnL', showfliers=False)
plt.title('Daily PnL Distribution by Sentiment (Outliers Excluded)')
plt.savefig('pnl_by_sentiment.png')
plt.close()

# %% [markdown]
# ### 2. Behavioral Changes: Fear vs Greed

# %%
behavior_by_sentiment = daily_account_metrics.groupby('Sentiment').agg(
    Avg_Num_Trades=('Num_Trades', 'mean'),
    Avg_Trade_Size=('Avg_Trade_Size', 'mean'),
    Long_Short_Ratio=('Long_Short_Ratio', 'mean')
).reset_index()
print("\nBehavior by Sentiment:")
print(behavior_by_sentiment)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
sns.barplot(data=behavior_by_sentiment, x='Sentiment', y='Avg_Num_Trades', ax=axes[0])
axes[0].set_title('Average Number of Trades per Day')

sns.barplot(data=behavior_by_sentiment, x='Sentiment', y='Avg_Trade_Size', ax=axes[1])
axes[1].set_title('Average Trade Size (USD)')

sns.barplot(data=behavior_by_sentiment, x='Sentiment', y='Long_Short_Ratio', ax=axes[2])
axes[2].set_title('Long/Short Ratio')

plt.tight_layout()
plt.savefig('behavior_by_sentiment.png')
plt.close()

# %% [markdown]
# ### 3. Trader Segmentation

# %%
# Segment traders based on their overall historical behavior
account_profiles = df.groupby('Account').agg(
    Total_Trades=('Timestamp', 'count'),
    Avg_Trade_Size=('Size USD', 'mean'),
    Total_PnL=('Closed PnL', 'sum')
).reset_index()

# Segments
# 1. High vs Low Size
median_size = account_profiles['Avg_Trade_Size'].median()
account_profiles['Size_Segment'] = np.where(account_profiles['Avg_Trade_Size'] >= median_size, 'High Size', 'Low Size')

# 2. Frequent vs Infrequent Traders
median_trades = account_profiles['Total_Trades'].median()
account_profiles['Frequency_Segment'] = np.where(account_profiles['Total_Trades'] >= median_trades, 'Frequent', 'Infrequent')

# Merge segments back to daily metrics
daily_account_metrics = pd.merge(daily_account_metrics, account_profiles[['Account', 'Size_Segment', 'Frequency_Segment']], on='Account', how='left')

# Analyze segments across sentiment
segment_performance = daily_account_metrics.groupby(['Size_Segment', 'Sentiment'])['Daily_PnL'].mean().reset_index()
print("\nSegment Performance (Trade Size):")
print(segment_performance)

plt.figure(figsize=(10, 6))
sns.barplot(data=daily_account_metrics, x='Size_Segment', y='Daily_PnL', hue='Sentiment')
plt.title('Average Daily PnL by Size Segment and Market Sentiment')
plt.savefig('segment_performance.png')
plt.close()

# %% [markdown]
# ### Insights
# 1. **Insight 1**: (To be filled after observing the data)
# 2. **Insight 2**: (To be filled after observing the data)
# 3. **Insight 3**: (To be filled after observing the data)

# %% [markdown]
# ## Part C: Strategy Recommendations
# 1. **Strategy 1**: (To be formulated)
# 2. **Strategy 2**: (To be formulated)
