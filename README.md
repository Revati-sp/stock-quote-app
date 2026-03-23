# Python Networking Stock Quote Practice

This project demonstrates Python networking by calling a financial data API and printing stock quote details.

## 1) Python development environment setup

Run these commands in this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 --version
```

## 2) Research: Python APIs for financial data

Common options you can use in Python:

- **Yahoo Finance (`yfinance`)** (used in this project): Python wrapper around Yahoo market data
- **Alpha Vantage**: stock/time-series API (requires free API key)
- **Finnhub**: real-time and historical market data (API key required)
- **IEX Cloud**: financial and market APIs (API key required)
- **Polygon.io**: stocks/options/forex/crypto APIs (API key required)

This implementation uses the `yfinance` Python API:

- `yfinance.Ticker(symbol).info`

## 3) Run the program

```bash
python3 stock_quote.py
```

or pass the symbol directly:

```bash
python3 stock_quote.py AAPL
```

## 4) Required output fields

The program prints:

- Current date and time
- Full company name
- Stock price
- Value change (`+` for increase, `-` for decrease)
- Percentage change (`+` for increase, `-` for decrease)

## 5) Error handling included

The program handles:

- empty input
- invalid symbol/no quote returned
- no network / API unreachable
- API timeout
- incomplete market data
- unexpected runtime errors
