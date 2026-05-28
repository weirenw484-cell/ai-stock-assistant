import pandas as pd
import yfinance as yf
import requests
import os
import feedparser

# Discord Webhook
webhook_url = os.environ["DISCORD_WEBHOOK"]

# 讀取持股
df = pd.read_csv("portfolio.csv")

message = "📈 今日持股晨報\n\n"

total_profit = 0

# ======================
# 美股摘要
# ======================

nasdaq = yf.Ticker("^IXIC")
sp500 = yf.Ticker("^GSPC")
nvda = yf.Ticker("NVDA")

nasdaq_hist = nasdaq.history(period="2d")
sp500_hist = sp500.history(period="2d")
nvda_hist = nvda.history(period="2d")

nasdaq_change = (
    (nasdaq_hist["Close"].iloc[-1] - nasdaq_hist["Close"].iloc[-2])
    / nasdaq_hist["Close"].iloc[-2]
) * 100

sp500_change = (
    (sp500_hist["Close"].iloc[-1] - sp500_hist["Close"].iloc[-2])
    / sp500_hist["Close"].iloc[-2]
) * 100

nvda_change = (
    (nvda_hist["Close"].iloc[-1] - nvda_hist["Close"].iloc[-2])
    / nvda_hist["Close"].iloc[-2]
) * 100

message += f"""
🇺🇸 美股狀況
Nasdaq: {nasdaq_change:.2f}%
S&P500: {sp500_change:.2f}%
NVIDIA: {nvda_change:.2f}%

"""

# ======================
# 持股損益
# ======================

message += "📊 我的持股\n"

for index, row in df.iterrows():

    stock = row["stock"]
    name = row["name"]
    shares = row["shares"]
    cost = row["cost"]

    try:

        ticker = yf.Ticker(stock)

        hist = ticker.history(period="1d")

        current_price = round(hist["Close"].iloc[-1], 2)

    except:

        current_price = 0

    profit = round(
        (current_price - cost) * shares,
        2
    )

    total_profit += profit

    message += f"""
{name}
現價：{current_price}
損益：{profit}

"""

message += f"\n📈 總損益：{total_profit}\n\n"

# ======================
# 持股新聞
# ======================

message += "📰 持股相關新聞\n"

for index, row in df.iterrows():

    stock_name = row["name"]

    rss_url = f"https://news.google.com/rss/search?q={stock_name}+股票&hl=zh-TW&gl=TW&ceid=TW:zh-Hant"

    feed = feedparser.parse(rss_url)

    message += f"\n【{stock_name}】\n"

    for entry in feed.entries[:2]:

        message += f"- {entry.title}\n"
        message += f"{entry.link}\n"

# Discord 限制
message = message[:1900]

# 發送 Discord
data = {
    "content": message
}

requests.post(webhook_url, json=data)

print("Discord 晨報發送成功 🚀")
