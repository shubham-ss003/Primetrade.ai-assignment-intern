# Primetrade.ai-assignment-intern


This repository contains the analysis and findings for the **Primetrade.ai Data Science Intern Assignment**. The project examines the relationship between market sentiment (via the Bitcoin Fear & Greed Index) and the actual trading behavior of users on the Hyperliquid platform.

---

## 📊 Project Overview
The goal of this analysis is to determine if market sentiment serves as a leading indicator for trader performance and activity. By merging sentiment data with on-chain trading metrics, we identified distinct patterns in how different trader segments respond to market volatility.

### Files
- `analysis.ipynb`: The Jupyter Notebook containing the data preparation, metrics calculation, and analysis visualizations.
- `analysis.py`: The raw Python script containing the analysis logic.
- `behavior_by_sentiment.png`: Visualization of trading behavior metrics.
- `pnl_by_sentiment.png`: Visualization of Daily PnL distribution.
- `segment_performance.png`: Visualization of how different trader segments perform based on market sentiment.

---

## 🛠 Methodology
1. **Data Loading & Cleaning**: The Fear/Greed Index and Historical Data were loaded, cleaned, and merged based on the daily date. Neutral classifications were filtered out to strictly compare Fear and Greed.
2. **Metrics Calculation**: Key metrics such as Daily PnL, Win Rate, Number of Trades, and Average Trade Size were calculated at the account level for each day.
3. **Behavioral Analysis**: Aggregated metrics were used to compare trader behavior and performance between Fear and Greed days.
4. **Segmentation**: Traders were segmented based on their overall historical trade sizes into 'High Size' and 'Low Size' traders.

---

## 📈 Key Insights

| Metric | Fear Days | Greed Days |
| :--- | :--- | :--- |
| **Average Daily PnL** | ~$5,185 | ~$4,144 |
| **Win Rate** | 84.2% | **85.6%** |
| **Avg Trades per Day** | **105** | 76 |
| **Avg Trade Size** | **$8,529** | $5,954 |

- **Average PnL is Higher on Fear Days**: Interestingly, while the win rate is slightly higher on Greed days, the average daily PnL is higher on Fear days. This suggests that trades during volatile/fearful times yield larger profits for the winners.
- **Traders are More Active During Fear**: The average number of trades per day jumps significantly on Fear days. Traders appear to capitalize on the volatility rather than stepping away.
- **Segment Performance Varies**: "High Size" traders perform substantially better on Fear days (~$9,778) than Greed days (~$5,752). Conversely, "Low Size" traders perform twice as well on Greed days (~$2,869) compared to Fear days (~$1,455).

---

## 💡 Actionable Strategies

### 1. Strategy Rule: Adaptive Sizing for Retail/Low-Size Traders
- **Rule**: "If Market Sentiment == Fear, then reduce trade frequency or sizing for smaller retail accounts."
- **Reasoning**: The data shows that 'Low Size' traders perform significantly worse during Fear days. Smaller accounts may lack the margin to handle high volatility.

### 2. Strategy Rule: Volatility Exploitation for High-Size Traders
- **Rule**: "If Market Sentiment == Fear, then increase capital allocation and trade frequency for High-Size/Institutional-level accounts."
- **Reasoning**: The 'High Size' segment generated massive outperformance during Fear days, likely profiting from price discrepancies.

---

## 🚀 How to Run

1. **Ensure you have the required datasets in the same directory:**
   - `fear_greed_index.xlsx`
   - `historical_data.xlsx`

2. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
