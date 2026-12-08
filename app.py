"""Portfolio Risk Dashboard - starter version (Day 1).

Downloads real adjusted close prices from Yahoo Finance and shows them.
Risk measures are added in the next steps (see README roadmap).
"""

import streamlit as st
import yfinance as yf

st.set_page_config(page_title="Portfolio Risk Dashboard", layout="wide")
st.title("Portfolio Risk Dashboard")

tickers_text = st.sidebar.text_input(
    "Tickers (comma separated)", "RELIANCE.NS, TCS.NS, INFY.NS"
)
period = st.sidebar.selectbox("History", ["1y", "2y", "5y"], index=1)

tickers = [t.strip().upper() for t in tickers_text.split(",") if t.strip()]


@st.cache_data(ttl=3600)
def load_prices(symbols, period):
    data = yf.download(symbols, period=period, auto_adjust=True, progress=False)
    return data["Close"].dropna()


if tickers:
    try:
        prices = load_prices(tickers, period)
        if prices.empty:
            st.warning("No price data found. Check the ticker symbols.")
        else:
            st.subheader("Closing prices")
            st.line_chart(prices)
            st.dataframe(prices.tail())
    except Exception as exc:
        st.error(f"Could not download data: {exc}")
else:
    st.info("Enter at least one ticker in the sidebar.")
