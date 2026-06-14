
from fastapi import FastAPI
from services.ticker_service import load_tickers
from engines.market_scanner import scan_market
from engines.smart_money import smart_money_signal
from agents.risk_agent import risk_analysis
from agents.portfolio_agent import portfolio_action

app = FastAPI(title="AI IHSG PRO V10")

@app.get("/")
def root():
    return {"system":"AI IHSG PRO V10"}

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/tickers")
def tickers():
    data = load_tickers()
    return {"count":len(data),"sample":data[:10]}

@app.get("/scan")
def scan(limit:int=20):
    return scan_market(limit)

@app.get("/smart-money/{ticker}")
def smart_money(ticker:str):
    return smart_money_signal(ticker)

@app.get("/risk/{ticker}")
def risk(ticker:str):
    return risk_analysis(ticker)

@app.get("/portfolio/{ticker}")
def portfolio(ticker:str):
    return portfolio_action(ticker)
