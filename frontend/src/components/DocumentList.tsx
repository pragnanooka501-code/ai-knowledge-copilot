import type { Document } from "../types";

interface DocumentListProps {
  documents: Document[];
  onDelete: (id: number) => Promise<void>;
  deletingId: number | null;
}

function formatBytes(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function formatDate(dateStr: string | null): string {
  if (!dateStr) return "—";
  return new Date(dateStr).toLocaleString();
}

function StatusBadge({ status, chunkCount, error }: {
  status: string;
  chunkCount: number | null;
  error: string | null;
}) {
  const styles: Record<string, string> = {
    pending: "bg-slate-100 text-slate-600",
    processing: "bg-amber-100 text-amber-700",
    indexed: "bg-green-100 text-green-700",
    failed: "bg-red-100 text-red-700",
  };

  const label =
    status === "indexed" && chunkCount != null
      ? `Indexed (${chunkCount} chunks)`
      : status;

  return (
    <span title={error || undefined}>
      <span
        className={`inline-block rounded-full px-2 py-0.5 text-xs font-medium capitalize ${
          styles[status] || styles.pending
        }`}
      >
        {label}
      </span>
    </span>
  );
}

export function DocumentList({ documents, onDelete, deletingId }: DocumentListProps) {
  if (documents.length === 0) {
    return (
      <div className="rounded-xl border border-slate-200 bg-white p-8 text-center text-slate-500">
        No documents yet. Upload your first file to get started.
      </div>
    );
  }

  return (
    <div className="overflow-hidden rounded-xl border border-slate-200 bg-white">
      <table className="w-full text-left text-sm">
        <thead className="border-b border-slate-200 bg-slate-50">
          <tr>
            <th className="px-4 py-3 font-medium text-slate-600">Name</th>
            <th className="px-4 py-3 font-medium text-slate-600">Type</th>
            <th className="px-4 py-3 font-medium text-slate-600">Size</th>
            <th className="px-4 py-3 font-medium text-slate-600">Status</th>
            <th className="px-4 py-3 font-medium text-slate-600">Uploaded</th>
            <th className="px-4 py-3 font-medium text-slate-600" />
          </tr>
        </thead>
        <tbody>
          {documents.map((doc) => (
            <tr key={doc.id} className="border-b border-slate-100 last:border-0">
              <td className="px-4 py-3 font-medium">{doc.original_filename}</td>
              <td className="px-4 py-3 uppercase text-slate-500">{doc.file_type}</td>
              <td className="px-4 py-3 text-slate-500">{formatBytes(doc.file_size)}</td>
              <td className="px-4 py-3">
                <StatusBadge
                  status={doc.processing_status}
                  chunkCount={doc.chunk_count}
                  error={doc.error_message}
                />
              </td>
              <td className="px-4 py-3 text-slate-500">{formatDate(doc.created_at)}</td>
              <td className="px-4 py-3 text-right">
                <button
                  onClick={() => onDelete(doc.id)}
                  disabled={deletingId === doc.id}
                  className="rounded-lg px-3 py-1 text-sm font-medium text-red-600 hover:bg-red-50 disabled:opacity-50"
                >
                  {deletingId === doc.id ? "Deleting..." : "Delete"}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
