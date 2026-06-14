import { useCallback, useEffect, useState } from "react";
import { api } from "../api/client";
import { DocumentList } from "../components/DocumentList";
import { DocumentSummaryModal } from "../components/DocumentSummaryModal";
import { FileUpload } from "../components/FileUpload";
import { useAuth } from "../contexts/AuthContext";
import type { Document } from "../types";

export function Documents() {
  const { token, user } = useAuth();
  const [documents, setDocuments] = useState<Document[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isUploading, setIsUploading] = useState(false);
  const [deletingId, setDeletingId] = useState<number | null>(null);
  const [summaryDocId, setSummaryDocId] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  const loadDocuments = useCallback(async () => {
    if (!token) return;
    try {
      const docs = await api.listDocuments(token);
      setDocuments(docs);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load documents");
    } finally {
      setIsLoading(false);
    }
  }, [token]);

  useEffect(() => {
    loadDocuments();
  }, [loadDocuments]);

  useEffect(() => {
    const hasProcessing = documents.some(
      (d) => d.processing_status === "pending" || d.processing_status === "processing",
    );
    if (!hasProcessing || !token) return;
    const interval = setInterval(loadDocuments, 3000);
    return () => clearInterval(interval);
  }, [documents, token, loadDocuments]);

  const handleUpload = async (file: File) => {
    if (!token) return;
    setIsUploading(true);
    try {
      const doc = await api.uploadDocument(token, file);
      setDocuments((prev) => [doc, ...prev]);
    } finally {
      setIsUploading(false);
    }
  };

  const handleDelete = async (id: number) => {
    if (!token) return;
    setDeletingId(id);
    try {
      await api.deleteDocument(token, id);
      setDocuments((prev) => prev.filter((d) => d.id !== id));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to delete document");
    } finally {
      setDeletingId(null);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Documents</h1>
        <p className="mt-1 text-slate-500">
          Welcome{user?.full_name ? `, ${user.full_name}` : ""}. Upload and manage your knowledge base.
        </p>
      </div>

      <section>
        <h2 className="mb-3 text-lg font-semibold text-slate-800">Upload Document</h2>
        <FileUpload onUpload={handleUpload} isUploading={isUploading} />
      </section>

      <section>
        <h2 className="mb-3 text-lg font-semibold text-slate-800">Your Documents</h2>
        {error && <p className="mb-3 text-sm text-red-600">{error}</p>}
        {isLoading ? (
          <div className="flex justify-center py-12">
            <div className="h-8 w-8 animate-spin rounded-full border-4 border-brand-500 border-t-transparent" />
          </div>
        ) : (
          <DocumentList
            documents={documents}
            onDelete={handleDelete}
            onSummarize={setSummaryDocId}
            deletingId={deletingId}
          />
        )}
      </section>

      {summaryDocId && token && (
        <DocumentSummaryModal
          documentId={summaryDocId}
          token={token}
          onClose={() => setSummaryDocId(null)}
        />
      )}
    </div>
  );
}
