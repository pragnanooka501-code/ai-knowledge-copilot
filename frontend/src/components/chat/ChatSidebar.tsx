import type { Conversation } from "../../types";

interface ChatSidebarProps {
  conversations: Conversation[];
  activeId: number | null;
  onSelect: (id: number) => void;
  onNewChat: () => void;
  onDelete: (id: number) => void;
}

export function ChatSidebar({
  conversations,
  activeId,
  onSelect,
  onNewChat,
  onDelete,
}: ChatSidebarProps) {
  return (
    <aside className="flex w-64 shrink-0 flex-col border-r border-slate-200 bg-slate-900 text-white">
      <div className="p-3">
        <button
          onClick={onNewChat}
          className="w-full rounded-lg border border-slate-600 px-3 py-2.5 text-sm font-medium hover:bg-slate-800"
        >
          + New chat
        </button>
      </div>

      <nav className="flex-1 overflow-y-auto px-2 pb-4">
        {conversations.length === 0 ? (
          <p className="px-3 py-2 text-xs text-slate-400">No conversations yet</p>
        ) : (
          conversations.map((conv) => (
            <div
              key={conv.id}
              className={`group mb-1 flex items-center rounded-lg ${
                activeId === conv.id ? "bg-slate-700" : "hover:bg-slate-800"
              }`}
            >
              <button
                onClick={() => onSelect(conv.id)}
                className="flex-1 truncate px-3 py-2.5 text-left text-sm"
              >
                {conv.title}
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  onDelete(conv.id);
                }}
                className="mr-2 hidden rounded p-1 text-slate-400 hover:bg-slate-600 hover:text-white group-hover:block"
                title="Delete chat"
              >
                ×
              </button>
            </div>
          ))
        )}
      </nav>
    </aside>
  );
}
