export interface StockQuote {
  symbol: string;
  company_name: string;
  stock_price: string;
  value_change: string;
  percent_change: string;
  is_positive: boolean;
  fetched_at: string;
}

export interface ApiError {
  error: string;
}
