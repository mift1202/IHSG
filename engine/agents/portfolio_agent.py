
from agents.risk_agent import risk_analysis

def portfolio_action(ticker):
    r = risk_analysis(ticker)

    action = "BUY" if r["risk"] == "LOW" else "HOLD"

    return {
        "ticker":ticker,
        "action":action,
        "confidence":0.75,
        "risk":r["risk"]
    }
