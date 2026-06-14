
import streamlit as st
import requests
import pandas as pd

st.title("AI IHSG PRO V10")

try:
    health = requests.get("http://ai-engine:8000/health",timeout=10)
    st.success("Backend Connected")
except Exception as e:
    st.error(f"Backend Error: {e}")

tab1,tab2,tab3,tab4 = st.tabs(
    ["Scanner","Smart Money","Risk","Portfolio"]
)

with tab1:
    if st.button("Scan Market"):
        r = requests.get("http://ai-engine:8000/scan",timeout=600)

        if r.status_code == 200:
            data = r.json()
            st.metric("Total IDX Stocks", data["total_tickers"])
            st.metric("Scanned", data["scanned"])
            st.dataframe(pd.DataFrame(data["top_rankings"]))
        else:
            st.error(r.text)

with tab2:
    t = st.text_input("Ticker","BBCA")

    if st.button("Check Smart Money"):
        r = requests.get(f"http://ai-engine:8000/smart-money/{t}")
        st.json(r.json())

with tab3:
    t2 = st.text_input("Risk Ticker","BBCA")

    if st.button("Check Risk"):
        r = requests.get(f"http://ai-engine:8000/risk/{t2}")
        st.json(r.json())

with tab4:
    t3 = st.text_input("Portfolio Ticker","BBCA")

    if st.button("Portfolio Action"):
        r = requests.get(f"http://ai-engine:8000/portfolio/{t3}")
        st.json(r.json())
