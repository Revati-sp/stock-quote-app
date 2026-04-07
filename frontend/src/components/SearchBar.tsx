import { KeyboardEvent, useRef } from "react";

const QUICK_PICKS = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "NVDA"];

interface Props {
  loading: boolean;
  onSearch: (symbol: string) => void;
}

export default function SearchBar({ loading, onSearch }: Props) {
  const inputRef = useRef<HTMLInputElement>(null);

  function submit() {
    const value = inputRef.current?.value.trim().toUpperCase() ?? "";
    onSearch(value);
  }

  function handleKeyDown(e: KeyboardEvent<HTMLInputElement>) {
    if (e.key === "Enter") submit();
  }

  function quickPick(symbol: string) {
    if (inputRef.current) inputRef.current.value = symbol;
    onSearch(symbol);
  }

  return (
    <div className="search-section">
      <div className="search-row">
        <input
          ref={inputRef}
          type="text"
          placeholder="Enter stock symbol (e.g. AAPL)"
          maxLength={10}
          autoComplete="off"
          spellCheck={false}
          onKeyDown={handleKeyDown}
          className="symbol-input"
        />
        <button onClick={submit} disabled={loading} className="search-btn">
          {loading ? "Loading…" : "Get Quote"}
        </button>
      </div>

      <div className="quick-picks">
        {QUICK_PICKS.map((s) => (
          <button key={s} className="chip" onClick={() => quickPick(s)}>
            {s}
          </button>
        ))}
      </div>
    </div>
  );
}
