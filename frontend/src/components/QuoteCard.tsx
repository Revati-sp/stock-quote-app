import type { StockQuote } from "../types";

interface Props {
  quote: StockQuote;
}

export default function QuoteCard({ quote }: Props) {
  const trend = quote.is_positive ? "positive" : "negative";
  const arrow = quote.is_positive ? "▲" : "▼";

  return (
    <div className="quote-card">
      <div className="quote-header">
        <div className="symbol-row">
          <span className="badge">{quote.symbol}</span>
        </div>
        <div className="company-name">{quote.company_name}</div>
        <div className="fetched-at">As of {quote.fetched_at}</div>
      </div>

      <div className="quote-body">
        <div className="stat">
          <div className="stat-label">Price (USD)</div>
          <div className="stat-value">${quote.stock_price}</div>
        </div>
        <div className="stat">
          <div className="stat-label">Change</div>
          <div className={`stat-value ${trend}`}>
            {arrow} {quote.value_change}
          </div>
        </div>
        <div className="stat">
          <div className="stat-label">% Change</div>
          <div className={`stat-value ${trend}`}>
            {arrow} {quote.percent_change}
          </div>
        </div>
      </div>
    </div>
  );
}
