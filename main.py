import pandas as pd
import yfinance as yf

# 讀取持股資料
df = pd.read_csv("portfolio.csv")

print("📈 我的持股")

total_profit = 0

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

    print(f"""
{name}
股票代號：{stock}
現價：{current_price}
成本：{cost}
損益：{profit}
""")

print(f"📊 總損益：{total_profit}")
