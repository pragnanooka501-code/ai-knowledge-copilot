import type { Message } from "../../types";

interface ChatMessageProps {
  message: Message;
}

export function ChatMessage({ message }: ChatMessageProps) {
  const isUser = message.role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-[85%] rounded-2xl px-4 py-3 ${
          isUser
            ? "bg-brand-600 text-white"
            : "border border-slate-200 bg-white text-slate-800"
        }`}
      >
        <p className="whitespace-pre-wrap text-sm leading-relaxed">{message.content}</p>

        {!isUser && message.sources && message.sources.length > 0 && (
          <div className="mt-3 border-t border-slate-100 pt-3">
            <p className="mb-2 text-xs font-medium text-slate-500">Sources</p>
            <div className="space-y-1">
              {message.sources.map((source, i) => (
                <p key={i} className="text-xs text-slate-500">
                  {source.original_filename}
                  {source.chunk_text && (
                    <span className="block truncate text-slate-400">
                      &ldquo;{source.chunk_text}&rdquo;
                    </span>
                  )}
                </p>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
