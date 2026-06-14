
import yfinance as yf

def risk_analysis(ticker):
    try:
        df = yf.download(f"{ticker}.JK",period="6mo",auto_adjust=True,progress=False)

        if df.empty:
            return {"ticker":ticker,"risk":"UNKNOWN","volatility_pct":0}

        close = df["Close"].squeeze()
        vol = float(close.pct_change().std()*100)

        risk = "LOW" if vol < 2 else "MEDIUM" if vol < 4 else "HIGH"

        return {
            "ticker":ticker,
            "risk":risk,
            "volatility_pct":round(vol,2)
        }
    except:
        return {"ticker":ticker,"risk":"UNKNOWN","volatility_pct":0}
