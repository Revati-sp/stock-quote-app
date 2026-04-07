import { useState } from "react";
import { fetchQuote } from "./api";
import ErrorBox from "./components/ErrorBox";
import QuoteCard from "./components/QuoteCard";
import SearchBar from "./components/SearchBar";
import Spinner from "./components/Spinner";
import type { StockQuote } from "./types";

type State =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; quote: StockQuote }
  | { status: "error"; message: string };

export default function App() {
  const [state, setState] = useState<State>({ status: "idle" });

  async function handleSearch(symbol: string) {
    if (!symbol) {
      setState({ status: "error", message: "Please enter a stock symbol." });
      return;
    }
    setState({ status: "loading" });
    const { data, error } = await fetchQuote(symbol);
    if (error) {
      setState({ status: "error", message: error });
    } else if (data) {
      setState({ status: "success", quote: data });
    }
  }

  return (
    <div className="page">
      <div className="container">
        <header className="header">
          <div className="logo">📈</div>
          <h1>Stock Quote Lookup</h1>
          <p>Real-time data powered by Yahoo Finance</p>
        </header>

        <div className="card">
          <SearchBar
            loading={state.status === "loading"}
            onSearch={handleSearch}
          />

          <div className="result">
            {state.status === "loading" && <Spinner />}
            {state.status === "error" && (
              <ErrorBox message={state.message} />
            )}
            {state.status === "success" && (
              <QuoteCard quote={state.quote} />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
