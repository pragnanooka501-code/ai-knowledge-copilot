import { Link, Outlet, useLocation } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";

export function Layout() {
  const { user, logout } = useAuth();
  const location = useLocation();
  const isChat = location.pathname.startsWith("/chat");

  return (
    <div className="min-h-screen">
      <header className="border-b border-slate-200 bg-white">
        <div
          className={`flex items-center justify-between px-4 py-4 ${
            isChat ? "w-full" : "mx-auto max-w-5xl"
          }`}
        >
          <div className="flex items-center gap-6">
            <Link to="/chat" className="text-xl font-bold text-brand-600">
              AI Knowledge Copilot
            </Link>
            <nav className="flex gap-4 text-sm">
              <Link
                to="/chat"
                className={`font-medium ${
                  isChat ? "text-brand-600" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                Chat
              </Link>
              <Link
                to="/dashboard"
                className={`font-medium ${
                  location.pathname === "/dashboard"
                    ? "text-brand-600"
                    : "text-slate-600 hover:text-slate-900"
                }`}
              >
                Documents
              </Link>
            </nav>
          </div>
          <div className="flex items-center gap-4">
            <span className="text-sm text-slate-600">{user?.email}</span>
            <button
              onClick={logout}
              className="rounded-lg border border-slate-300 px-3 py-1.5 text-sm font-medium text-slate-700 hover:bg-slate-50"
            >
              Logout
            </button>
          </div>
        </div>
      </header>
      <main className={isChat ? "" : "mx-auto max-w-5xl px-4 py-8"}>
        <Outlet />
      </main>
    </div>
  );
}
