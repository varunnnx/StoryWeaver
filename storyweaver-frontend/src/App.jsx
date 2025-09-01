// src/App.jsx
import { useState } from "react";
import "./app.css";      // local styles
import "./index.css";    // global resets (optional)

export default function App() {
  const [prompt, setPrompt] = useState("");
  const [story, setStory] = useState("");
  const [loading, setLoading] = useState(false);

  // Backend API base (set VITE_API_URL in .env if deploying)
  const API_BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

  const generateStory = async () => {
    if (!prompt.trim()) return;
    setLoading(true);
    setStory("");

    try {
      const res = await fetch(`${API_BASE}/generate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt }),  // ✅ sending prompt only
      });

      if (!res.ok) {
        const errorText = await res.text();
        throw new Error(`HTTP ${res.status}: ${errorText}`);
      }

      const data = await res.json();
      setStory(data.response || "⚠️ No story returned."); // ✅ match backend key
    } catch (err) {
      console.error("Fetch error:", err);
      setStory("❌ Could not reach backend. Check if backend is running and CORS is set up.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="card">
        <h1 className="title">✨ StoryWeaver</h1>
        <p className="subtitle">Type an idea and we'll weave a vivid short story for you.</p>

        <div className="controls">
          <textarea
            placeholder="e.g. 'a knight and princess, a moonlit cliff, a dragon'"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
          />
          <button className="btn" onClick={generateStory} disabled={loading}>
            {loading ? "Weaving..." : "Generate Story 🚀"}
          </button>
        </div>

        <div className="output" role="region" aria-live="polite">
          {story ? (
            <pre style={{ whiteSpace: "pre-wrap", margin: 0 }}>{story}</pre>
          ) : (
            <p style={{ opacity: 0.7 }}>Your story will appear here.</p>
          )}
        </div>
      </div>
    </div>
  );
}
