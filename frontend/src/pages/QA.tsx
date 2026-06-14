import { FormEvent, useState } from "react";
import { api } from "../api/client";
import { useAuth } from "../contexts/AuthContext";
import type { CrossDocumentQAResponse, MessageSource } from "../types";

export function QA() {
  const { token } = useAuth();

  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState<CrossDocumentQAResponse | null>(null);
  const [isAsking, setIsAsking] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();

    if (!token || !question.trim()) return;

    setIsAsking(true);
    setError(null);

    try {
      const result = await api.crossDocumentQA(token, question.trim());
      setResponse(result);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : "Failed to get answer");
    } finally {
      setIsAsking(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">
          Cross-Document Q&A
        </h1>
        <p className="mt-1 text-slate-500">
          Ask questions that synthesize information across all your uploaded
          documents.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-3">
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question about your uploaded documents..."
          rows={3}
          className="w-full rounded-xl border border-slate-300 px-4 py-3 text-sm focus:border-brand-500 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
        />

        <button
          type="submit"
          disabled={isAsking || !question.trim()}
          className="rounded-xl bg-brand-600 px-6 py-2.5 text-sm font-medium text-white hover:bg-brand-700 disabled:opacity-50"
        >
          {isAsking ? "Analyzing..." : "Ask across documents"}
        </button>
      </form>

      {error && (
        <p className="text-sm text-red-600">
          {error}
        </p>
      )}

      {response && (
        <div className="space-y-4">
          <div className="rounded-xl border border-slate-200 bg-white p-5">
            <p className="mb-1 text-xs font-medium uppercase text-slate-400">
              Answer
            </p>

            <p className="whitespace-pre-wrap text-sm leading-relaxed text-slate-800">
              {response.answer}
            </p>

            <p className="mt-3 text-xs text-slate-400">
              Searched {response.documents_searched} document(s)
            </p>
          </div>

          {response.sources.length > 0 && (
            <div className="rounded-xl border border-slate-200 bg-white p-5">
              <p className="mb-3 text-sm font-medium text-slate-600">
                Sources
              </p>

              <div className="space-y-2">
                {response.sources.map(
                  (source: MessageSource, i: number) => (
                    <div
                      key={i}
                      className="rounded-lg bg-slate-50 p-3 text-xs text-slate-600"
                    >
                      <span className="font-medium text-brand-600">
                        {source.original_filename ?? "Unknown document"}
                      </span>

                      {source.chunk_text && (
                        <p className="mt-1 text-slate-500">
                          "{source.chunk_text}"
                        </p>
                      )}
                    </div>
                  )
                )}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}