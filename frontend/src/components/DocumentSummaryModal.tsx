import { useEffect, useState } from "react";
import { api } from "../api/client";
import type { DocumentSummary } from "../types";

interface DocumentSummaryModalProps {
  documentId: number;
  token: string;
  onClose: () => void;
}

export function DocumentSummaryModal({ documentId, token, onClose }: DocumentSummaryModalProps) {
  const [summary, setSummary] = useState<DocumentSummary | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<"short" | "detailed" | "takeaways">("short");

  useEffect(() => {
    setIsLoading(true);
    api
      .generateDocumentSummary(token, documentId)
      .then(setSummary)
      .catch((err) => setError(err instanceof Error ? err.message : "Failed to load summary"))
      .finally(() => setIsLoading(false));
  }, [token, documentId]);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40 p-4">
      <div className="max-h-[85vh] w-full max-w-2xl overflow-hidden rounded-2xl bg-white shadow-xl">
        <div className="flex items-center justify-between border-b border-slate-200 px-6 py-4">
          <h2 className="text-lg font-semibold text-slate-900">AI Summary</h2>
          <button onClick={onClose} className="text-slate-400 hover:text-slate-600">✕</button>
        </div>

        <div className="flex gap-1 border-b border-slate-200 px-6">
          {(["short", "detailed", "takeaways"] as const).map((t) => (
            <button
              key={t}
              onClick={() => setTab(t)}
              className={`px-3 py-2 text-sm font-medium capitalize ${
                tab === t
                  ? "border-b-2 border-brand-600 text-brand-600"
                  : "text-slate-500 hover:text-slate-700"
              }`}
            >
              {t === "takeaways" ? "Key Takeaways" : `${t} summary`}
            </button>
          ))}
        </div>

        <div className="overflow-y-auto px-6 py-4" style={{ maxHeight: "60vh" }}>
          {isLoading && (
            <div className="flex justify-center py-12">
              <div className="h-8 w-8 animate-spin rounded-full border-4 border-brand-500 border-t-transparent" />
            </div>
          )}
          {error && <p className="text-sm text-red-600">{error}</p>}
          {summary && !isLoading && (
            <>
              {tab === "short" && (
                <p className="text-sm leading-relaxed text-slate-700">{summary.short_summary}</p>
              )}
              {tab === "detailed" && (
                <p className="whitespace-pre-wrap text-sm leading-relaxed text-slate-700">
                  {summary.detailed_summary}
                </p>
              )}
              {tab === "takeaways" && (
                <ul className="list-inside list-disc space-y-2 text-sm text-slate-700">
                  {summary.key_takeaways.map((item, i) => (
                    <li key={i}>{item}</li>
                  ))}
                </ul>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
}
