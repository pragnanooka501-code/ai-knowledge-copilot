export interface User {
  id: number;
  email: string;
  full_name: string | null;
  created_at: string | null;
}

export interface Token {
  access_token: string;
  token_type: string;
}

export interface Document {
  id: number;
  filename: string;
  original_filename: string;
  file_type: string;
  file_size: number;
  processing_status: string;
  chunk_count: number | null;
  error_message: string | null;
  created_at: string | null;
}
export interface Conversation {
  id: number;
  title: string;
  created_at: string | null;
  updated_at: string | null;
}

export interface MessageSource {
  document_id: number | null;
  original_filename: string | null;
  chunk_text: string | null;
  score: number | null;
}

export interface Message {
  id: number;
  role: "user" | "assistant";
  content: string;
  sources: MessageSource[] | null;
  created_at: string | null;
}

export interface SendMessageResponse {
  user_message: Message;
  assistant_message: Message;
}

export interface CrossDocumentQAResponse {
  question: string;
  answer: string;
  sources: MessageSource[];
  documents_searched: number;
}