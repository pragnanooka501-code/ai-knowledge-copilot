import { FormEvent, useState } from "react";
import { api } from "../api/client";
import { useAuth } from "../contexts/AuthContext";
import type { SearchResult } from "../types";

export function Search() {
  const { token } = useAuth();
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [searchedQuery, setSearchedQuery] = useState("");
  const [isSearching, setIsSearching] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearch = async (e: FormEvent) => {
    e.preventDefault();
    if (!token || !query.trim()) return;

    setIsSearching(true);
    setError(null);
    try {
      const response = await api.semanticSearch(token, query.trim());
      setResults(response.results);
      setSearchedQuery(response.query);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Search failed");
    } finally {
      setIsSearching(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Semantic Search</h1>
        <p className="mt-1 text-slate-500">
          Search across all your uploaded documents using AI embeddings.
        </p>
      </div>

      <form onSubmit={handleSearch} className="flex gap-3">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search your knowledge base..."
          className="flex-1 rounded-xl border border-slate-300 px-4 py-3 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
        />
        <button
          type="submit"
          disabled={isSearching || !query.trim()}
          className="rounded-xl bg-brand-600 px-6 py-3 text-sm font-medium text-white hover:bg-brand-700 disabled:opacity-50"
        >
          {isSearching ? "Searching..." : "Search"}
        </button>
      </form>

      {error && <p className="text-sm text-red-600">{error}</p>}

      {searchedQuery && (
        <p className="text-sm text-slate-500">
          {results.length} result{results.length !== 1 ? "s" : ""} for &ldquo;{searchedQuery}&rdquo;
        </p>
      )}

      <div className="space-y-3">
        {results.map((result) => (
          <div
            key={result.chunk_id}
            className="rounded-xl border border-slate-200 bg-white p-4"
          >
            <div className="mb-2 flex items-center justify-between">
              <span className="text-sm font-medium text-brand-600">
                {result.original_filename || "Unknown document"}
              </span>
              {result.score != null && (
                <span className="text-xs text-slate-400">
                  relevance: {(1 - result.score).toFixed(3)}
                </span>
              )}
            </div>
            <p className="text-sm leading-relaxed text-slate-700">{result.text}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
