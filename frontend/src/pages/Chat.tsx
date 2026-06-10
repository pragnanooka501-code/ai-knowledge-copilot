import { useCallback, useEffect, useRef, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { api } from "../api/client";
import { ChatInput } from "../components/chat/ChatInput";
import { ChatMessage } from "../components/chat/ChatMessage";
import { ChatSidebar } from "../components/chat/ChatSidebar";
import { useAuth } from "../contexts/AuthContext";
import type { Conversation, Message } from "../types";

export function Chat() {
  const { token } = useAuth();
  const navigate = useNavigate();
  const { conversationId } = useParams();
  const activeId = conversationId ? Number(conversationId) : null;

  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const loadConversations = useCallback(async () => {
    if (!token) return;
    const convs = await api.listConversations(token);
    setConversations(convs);
  }, [token]);

  const loadMessages = useCallback(
    async (id: number) => {
      if (!token) return;
      setIsLoading(true);
      setError(null);
      try {
        const msgs = await api.getMessages(token, id);
        setMessages(msgs);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load messages");
      } finally {
        setIsLoading(false);
      }
    },
    [token],
  );

  useEffect(() => {
    loadConversations();
  }, [loadConversations]);

  useEffect(() => {
    if (activeId && !Number.isNaN(activeId)) {
      loadMessages(activeId);
    } else {
      setMessages([]);
    }
  }, [activeId, loadMessages]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isSending]);

  const handleNewChat = async () => {
    if (!token) return;
    const conv = await api.createConversation(token);
    await loadConversations();
    navigate(`/chat/${conv.id}`);
  };

  const handleSelect = (id: number) => {
    navigate(`/chat/${id}`);
  };

  const handleDelete = async (id: number) => {
    if (!token) return;
    await api.deleteConversation(token, id);
    await loadConversations();
    if (activeId === id) {
      navigate("/chat");
    }
  };

  const handleSend = async (content: string) => {
    if (!token) return;

    let convId = activeId;

    if (!convId) {
      const conv = await api.createConversation(token);
      convId = conv.id;
      await loadConversations();
      navigate(`/chat/${convId}`, { replace: true });
    }

    setIsSending(true);
    setError(null);

    const optimisticUser: Message = {
      id: Date.now(),
      role: "user",
      content,
      sources: null,
      created_at: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, optimisticUser]);

    try {
      const response = await api.sendMessage(token, convId, content);
      setMessages((prev) => [
        ...prev.filter((m) => m.id !== optimisticUser.id),
        response.user_message,
        response.assistant_message,
      ]);
      await loadConversations();
    } catch (err) {
      setMessages((prev) => prev.filter((m) => m.id !== optimisticUser.id));
      setError(err instanceof Error ? err.message : "Failed to send message");
    } finally {
      setIsSending(false);
    }
  };

  return (
    <div className="flex h-[calc(100vh-65px)] overflow-hidden">
      <ChatSidebar
        conversations={conversations}
        activeId={activeId}
        onSelect={handleSelect}
        onNewChat={handleNewChat}
        onDelete={handleDelete}
      />

      <div className="flex flex-1 flex-col bg-slate-50">
        <div className="flex-1 overflow-y-auto">
          <div className="mx-auto max-w-3xl space-y-4 px-4 py-6">
            {!activeId && messages.length === 0 && (
              <div className="flex min-h-[50vh] flex-col items-center justify-center text-center">
                <h2 className="text-2xl font-semibold text-slate-800">
                  AI Knowledge Copilot
                </h2>
                <p className="mt-2 max-w-md text-sm text-slate-500">
                  Ask questions about your uploaded documents. Answers are generated using
                  RAG — your docs are searched, relevant chunks retrieved, and Gemini
                  produces a grounded response.
                </p>
              </div>
            )}

            {isLoading ? (
              <div className="flex justify-center py-12">
                <div className="h-8 w-8 animate-spin rounded-full border-4 border-brand-500 border-t-transparent" />
              </div>
            ) : (
              messages.map((msg) => <ChatMessage key={msg.id} message={msg} />)
            )}

            {isSending && (
              <div className="flex justify-start">
                <div className="rounded-2xl border border-slate-200 bg-white px-4 py-3">
                  <div className="flex gap-1">
                    <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:-0.3s]" />
                    <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400 [animation-delay:-0.15s]" />
                    <span className="h-2 w-2 animate-bounce rounded-full bg-slate-400" />
                  </div>
                </div>
              </div>
            )}

            {error && (
              <p className="rounded-lg bg-red-50 px-4 py-2 text-sm text-red-600">{error}</p>
            )}

            <div ref={messagesEndRef} />
          </div>
        </div>

        <ChatInput onSend={handleSend} disabled={isSending} />
      </div>
    </div>
  );
}
