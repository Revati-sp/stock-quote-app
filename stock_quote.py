#!/usr/bin/env python3
"""
Fetch and display stock information for a symbol.

Outputs:
- Current date and time
- Full company name
- Stock price
- Value change (+/-)
- Percentage change (+/-)
"""

from __future__ import annotations

import socket
import sys
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime
from io import StringIO
from typing import Any, Dict

import requests
import yfinance as yf


class StockLookupError(Exception):
    """Raised when stock data cannot be retrieved or parsed."""


def fetch_stock_data(symbol: str) -> Dict[str, Any]:
    """
    Retrieve stock quote data for a single ticker symbol from Yahoo Finance.
    """
    normalized_symbol = symbol.strip().upper()
    try:
        ticker = yf.Ticker(normalized_symbol)
        # yfinance can print HTTP errors for invalid symbols; capture noisy output.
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
        raise StockLookupError(f"Failed to fetch data for symbol '{normalized_symbol}'.") from err

    if not isinstance(info, dict) or not info:
        raise StockLookupError("Invalid stock symbol or no market data returned.")

    return info


def format_change(value: float) -> str:
    """Return value with explicit sign and 2 decimal places."""
    return f"{value:+.2f}"


def format_percent_change(value: float) -> str:
    """Return percentage value with explicit sign and 2 decimal places."""
    return f"{value:+.2f}%"


def print_stock_report(symbol: str) -> None:
    """Fetch stock info and print required report lines."""
    quote = fetch_stock_data(symbol)

    company_name = quote.get("longName") or quote.get("shortName")
    if not company_name:
        company_name = "N/A"

    stock_price = quote.get("regularMarketPrice")
    value_change = quote.get("regularMarketChange")
    percent_change = quote.get("regularMarketChangePercent")

    missing_fields = [
        name
        for name, value in [
            ("regularMarketPrice", stock_price),
            ("regularMarketChange", value_change),
            ("regularMarketChangePercent", percent_change),
        ]
        if value is None
    ]
    if missing_fields:
        raise StockLookupError(f"Market data incomplete for symbol '{symbol.upper()}'.")

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"Current date and time: {current_time}")
    print(f"Company name: {company_name}")
    print(f"Stock price: {stock_price:.2f}")
    print(f"Value change: {format_change(float(value_change))}")
    print(f"Percentage change: {format_percent_change(float(percent_change))}")


def main() -> int:
    """Program entrypoint."""
    if len(sys.argv) >= 2:
        symbol = sys.argv[1].strip()
    else:
        symbol = input("Enter a stock symbol (e.g., AAPL): ").strip()

    if not symbol:
        print("Error: stock symbol cannot be empty.")
        return 1

    try:
        print_stock_report(symbol)
    except StockLookupError as err:
        print(f"Error: {err}")
        return 1
    except KeyboardInterrupt:
        print("\nCancelled by user.")
        return 130
    except Exception as err:
        print(f"Unexpected error: {err}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
