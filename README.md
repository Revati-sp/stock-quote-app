# Stock Quote App

A full-stack stock quote lookup application built with a **Python Flask** backend and a **React TypeScript** frontend. It fetches real-time stock data from Yahoo Finance and displays it in a clean, modern web UI.

---

## Tech Stack

### Backend
| Tool | Purpose |
|---|---|
| **Python 3** | Core language |
| **Flask** | Web framework / REST API server |
| **flask-cors** | Allow cross-origin requests from the React dev server |
| **yfinance** | Yahoo Finance API wrapper — fetches live stock quotes |
| **requests** | HTTP client (used internally by yfinance) |

### Frontend
| Tool | Purpose |
|---|---|
| **React 18** | UI component library |
| **TypeScript** | Type-safe JavaScript |
| **Vite** | Fast dev server and build tool |
| **CSS3** | Styling (glassmorphism dark theme) |

---

## Project Structure

```
stock-quote-app/
├── app.py                  ← Flask REST API (runs on port 5000)
├── stock_quote.py          ← Original CLI tool (standalone)
├── requirements.txt        ← Python dependencies
├── templates/
│   └── index.html          ← Legacy HTML frontend (plain JS)
└── frontend/               ← React + TypeScript frontend (Vite)
    ├── vite.config.ts      ← Dev server config + proxy to Flask
    └── src/
        ├── main.tsx        ← React entry point
        ├── App.tsx         ← Root component with state machine
        ├── api.ts          ← Typed fetch wrapper for /quote endpoint
        ├── types.ts        ← TypeScript interfaces (StockQuote, ApiError)
        ├── index.css       ← Global styles
        └── components/
            ├── SearchBar.tsx   ← Symbol input + quick-pick chips
            ├── QuoteCard.tsx   ← Displays fetched stock data
            ├── ErrorBox.tsx    ← Styled error message display
            └── Spinner.tsx     ← Loading indicator
```

---

## How It Works

### Data Flow

```
User types symbol
      ↓
React (SearchBar)
      ↓  fetch /quote?symbol=AAPL
Vite proxy (port 3000)
      ↓  forwards to
Flask API (port 5000)
      ↓  calls
yfinance → Yahoo Finance API
      ↓  returns JSON
Flask → React → QuoteCard displayed
```

### Backend (`app.py`)

- `GET /quote?symbol=AAPL` — accepts a stock ticker symbol
- Calls `yfinance.Ticker(symbol).info` to fetch live market data
- Extracts: company name, price, value change, percent change, timestamp
- Returns a JSON response with all fields, or a `{"error": "..."}` on failure

### Frontend (`frontend/src/`)

- **`App.tsx`** manages a 4-state machine: `idle → loading → success | error`
- **`api.ts`** sends a `fetch()` request to `/quote` and handles typed responses
- **`SearchBar.tsx`** provides a text input and 6 quick-pick chip buttons (AAPL, GOOGL, MSFT, TSLA, AMZN, NVDA)
- **`QuoteCard.tsx`** renders the result with green color for gains, red for losses
- The Vite dev server proxies all `/quote` requests to Flask on port 5000, so there are no CORS issues

### CLI Tool (`stock_quote.py`)

A standalone command-line version (no Flask needed) that prints the same stock info directly to the terminal.

---

## Output Fields

Every quote lookup returns:

| Field | Example |
|---|---|
| Current date and time | `2026-03-23 15:17:16` |
| Full company name | `Apple Inc.` |
| Stock price | `251.49` |
| Value change | `+3.50` |
| Percentage change | `+1.41%` |

---

## Error Handling

Both the CLI and web app handle:

- Empty or missing stock symbol
- Invalid / unknown symbol (no data returned)
- No network / internet connection
- API request timeout
- Incomplete market data fields
- Unexpected runtime exceptions

---

## Setup & Run

### 1. Clone and set up Python environment

```bash
git clone https://github.com/YOUR_USERNAME/stock-quote-app.git
cd stock-quote-app

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Install frontend dependencies

```bash
cd frontend
npm install
cd ..
```

### 3. Run the app (two terminals)

**Terminal 1 — Flask API:**
```bash
source .venv/bin/activate
python3 app.py
```

**Terminal 2 — React frontend:**
```bash
cd frontend
npm run dev
```

Open **http://localhost:3000** in your browser.

### 4. CLI usage (no server needed)

```bash
source .venv/bin/activate
python3 stock_quote.py AAPL
```

---

## Research: Python Financial Data APIs

| API | Notes |
|---|---|
| **yfinance** (used) | Free, no API key, Yahoo Finance data |
| **Alpha Vantage** | Free tier available, API key required |
| **Finnhub** | Real-time data, API key required |
| **IEX Cloud** | Rich data, API key required |
| **Polygon.io** | Stocks/crypto/forex, API key required |
