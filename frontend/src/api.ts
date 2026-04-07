import type { ApiError, StockQuote } from "./types";

export async function fetchQuote(
  symbol: string
): Promise<{ data: StockQuote | null; error: string | null }> {
  if (!symbol.trim()) {
    return { data: null, error: "Please enter a stock symbol." };
  }

  try {
    const res = await fetch(
      `/quote?symbol=${encodeURIComponent(symbol.trim().toUpperCase())}`
    );
    const json: StockQuote | ApiError = await res.json();

    if (!res.ok || "error" in json) {
      return {
        data: null,
        error: (json as ApiError).error ?? "Failed to retrieve stock data.",
      };
    }

    return { data: json as StockQuote, error: null };
  } catch {
    return {
      data: null,
      error: "Network error. Please check your connection and try again.",
    };
  }
}
