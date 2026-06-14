import type {
  Conversation,
  Document,
  Message,
  SendMessageResponse,
  Token,
  User,
} from "../types";

const API_BASE = import.meta.env.VITE_API_URL || "";

class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

async function request<T>(
  path: string,
  options: RequestInit = {},
  token?: string | null,
): Promise<T> {
  const headers: Record<string, string> = {
    ...(options.headers as Record<string, string>),
  };

  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  if (options.body && !(options.body instanceof FormData)) {
    headers["Content-Type"] = "application/json";
  }

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    let detail = "Request failed";
    try {
      const data = await response.json();
      detail = data.detail || detail;
    } catch {
      // ignore parse errors
    }
    throw new ApiError(detail, response.status);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return response.json();
}

export const api = {
  signup: (email: string, password: string, fullName?: string) =>
    request<User>("/api/auth/signup", {
      method: "POST",
      body: JSON.stringify({ email, password, full_name: fullName || null }),
    }),

  login: (email: string, password: string) =>
    request<Token>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  getMe: (token: string) => request<User>("/api/auth/me", {}, token),

  listDocuments: (token: string) =>
    request<Document[]>("/api/documents", {}, token),

  uploadDocument: (token: string, file: File) => {
    const formData = new FormData();
    formData.append("file", file);
    return request<Document>(
      "/api/documents",
      { method: "POST", body: formData },
      token,
    );
  },

  deleteDocument: (token: string, documentId: number) =>
    request<void>(`/api/documents/${documentId}`, { method: "DELETE" }, token),

  listConversations: (token: string) =>
    request<Conversation[]>("/api/conversations", {}, token),

  createConversation: (token: string, title = "New Chat") =>
    request<Conversation>(
      "/api/conversations",
      { method: "POST", body: JSON.stringify({ title }) },
      token,
    ),

  getMessages: (token: string, conversationId: number) =>
    request<Message[]>(`/api/conversations/${conversationId}/messages`, {}, token),

  sendMessage: (token: string, conversationId: number, content: string) =>
    request<SendMessageResponse>(
      `/api/conversations/${conversationId}/messages`,
      { method: "POST", body: JSON.stringify({ content }) },
      token,
    ),

  deleteConversation: (token: string, conversationId: number) =>
    request<void>(`/api/conversations/${conversationId}`, { method: "DELETE" }, token),

  crossDocumentQA: (token: string, question: string) =>
    request<any>("/api/qa", {
      method: "POST",
      body: JSON.stringify({ question }),
    }, token),

  semanticSearch: (token: string, query: string) =>
    request<any>("/api/search", {
      method: "POST",
      body: JSON.stringify({ query }),
    }, token),
};

  

export { ApiError };

