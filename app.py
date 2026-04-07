#!/usr/bin/env python3
"""
Flask web application for live stock quotes using Yahoo Finance (yfinance).
"""

from __future__ import annotations

import socket
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from io import StringIO
from typing import Any, Dict, Optional, Tuple

import requests
import yfinance as yf
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


class StockLookupError(Exception):
    """Raised when stock data cannot be retrieved or parsed."""


def fetch_stock_data(symbol: str) -> Dict[str, Any]:
    """Retrieve stock quote data for a single ticker symbol from Yahoo Finance."""
    normalized_symbol = symbol.strip().upper()
    try:
        ticker = yf.Ticker(normalized_symbol)
        with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
            info = ticker.info
    except requests.exceptions.Timeout as err:
        raise StockLookupError("Network timeout while contacting finance API.") from err
    except requests.exceptions.ConnectionError as err:
        raise StockLookupError(
            "Unable to reach finance API. Please check your internet connection."
        ) from err
    except socket.timeout as err:
        raise StockLookupError("Network timeout while contacting finance API.") from err
    except requests.exceptions.RequestException as err:
        raise StockLookupError(f"Finance API request failed: {err}") from err
    except Exception as err:
        raise StockLookupError(
            f"Failed to fetch data for symbol '{normalized_symbol}'."
        ) from err

    if not isinstance(info, dict) or not info:
        raise StockLookupError("Invalid stock symbol or no market data returned.")

    return info


def build_quote(symbol: str) -> Tuple[Optional[Dict], Optional[str]]:
    """
    Return (quote_dict, error_message).
    On success error_message is None; on failure quote_dict is None.
    """
    if not symbol or not symbol.strip():
        return None, "Stock symbol cannot be empty."

    try:
        raw = fetch_stock_data(symbol)
    except StockLookupError as err:
        return None, str(err)
    except Exception as err:
        return None, f"Unexpected error: {err}"

    company_name = raw.get("longName") or raw.get("shortName") or "N/A"
    stock_price = raw.get("regularMarketPrice")
    value_change = raw.get("regularMarketChange")
    percent_change = raw.get("regularMarketChangePercent")

    if stock_price is None or value_change is None or percent_change is None:
        return None, f"Market data incomplete for symbol '{symbol.upper()}'."

    value_change = float(value_change)
    percent_change = float(percent_change)
    is_positive = value_change >= 0

    quote = {
        "symbol": symbol.strip().upper(),
        "company_name": company_name,
        "stock_price": f"{stock_price:.2f}",
        "value_change": f"{value_change:+.2f}",
        "percent_change": f"{percent_change:+.2f}%",
        "is_positive": is_positive,
        "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    return quote, None


@app.route("/quote")
def quote():
    symbol = request.args.get("symbol", "").strip()
    data, error = build_quote(symbol)
    if error:
        return jsonify({"error": error}), 400
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
