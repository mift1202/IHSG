
from concurrent.futures import ThreadPoolExecutor
import yfinance as yf
import ta
from services.ticker_service import load_tickers

def score_symbol(symbol):
    try:
        df = yf.download(f"{symbol}.JK", period="1y", auto_adjust=True, progress=False)

        if len(df) < 100:
            return None

        c = df["Close"].squeeze()
        v = df["Volume"].squeeze()

        last_price = float(c.iloc[-1])
        prev_price = float(c.iloc[-2])

        rsi = ta.momentum.rsi(c,14).iloc[-1]
        sma20 = ta.trend.sma_indicator(c,20).iloc[-1]
        sma50 = ta.trend.sma_indicator(c,50).iloc[-1]
        macd = ta.trend.macd_diff(c).iloc[-1]

        vr = float(v.iloc[-1] / v.tail(20).mean())

        score = 0
        score += 40 if sma20 > sma50 else 0
        score += 20 if rsi < 70 else 0
        score += 20 if macd > 0 else 0
        score += 20 if vr > 1.5 else 0

        return {
            "ticker":symbol,
            "price":round(last_price,2),
            "prev_close":round(prev_price,2),
            "change_pct":round((last_price-prev_price)/prev_price*100,2),
            "rsi":round(float(rsi),2),
            "volume_ratio":round(vr,2),
            "score":score
        }
    except:
        return None

def scan_market(limit=20):
    tickers = load_tickers()

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(score_symbol, tickers))

    results = [r for r in results if r]
    results.sort(key=lambda x:x["score"], reverse=True)

    return {
        "total_tickers":len(tickers),
        "scanned":len(results),
        "top_rankings":results[:limit]
    }
