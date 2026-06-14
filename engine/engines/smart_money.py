
import yfinance as yf

def smart_money_signal(ticker):
    try:
        df = yf.download(f"{ticker}.JK",period="3mo",auto_adjust=True,progress=False)
        vol = df["Volume"].squeeze()
        ratio = float(vol.iloc[-1]/vol.tail(20).mean())

        return {
            "ticker":ticker,
            "signal":"ACCUMULATION" if ratio > 2 else "NORMAL",
            "confidence":round(min(ratio*30,99),2)
        }
    except:
        return {"ticker":ticker,"signal":"UNKNOWN","confidence":0}
