# Portfolio Risk Dashboard

A Streamlit web app that measures the risk and return of a stock portfolio using **real market data** (Yahoo Finance via `yfinance`).

> **Status: work in progress.** Built step by step; the checklist below shows what is done.

## Planned features

- Choose tickers (for example `RELIANCE.NS`, `TCS.NS`, `INFY.NS`) and weights
- Annualized return, volatility and Sharpe ratio
- Maximum drawdown and historical VaR (95%)
- Correlation heatmap and cumulative return chart
- Monte Carlo search for better portfolio weights
- Live deployment on Streamlit Community Cloud

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Roadmap

- [x] Day 1: project setup and starter app that downloads real prices
- [ ] Day 2: return, volatility and Sharpe ratio, with unit tests
- [ ] Day 3: drawdown and VaR, with unit tests
- [ ] Day 4: charts (price, cumulative return, correlation heatmap)
- [ ] Day 5: Monte Carlo weight search
- [ ] Day 6: error handling and input validation
- [ ] Day 7: deploy and add screenshots and live link here

## Tech

Python, Streamlit, pandas, NumPy, yfinance

## Related

Command-line version: [portfolio-risk-analyzer](https://github.com/mohdamanfintech/portfolio-risk-analyzer)

## License

MIT
