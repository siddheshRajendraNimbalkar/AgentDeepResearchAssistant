"use client";

import { useState } from "react";

interface Props {
  onSubmit: (query: string) => void;
}

export default function ChatInput({ onSubmit }: Props) {
  const [query, setQuery] = useState("");

  return (
    <div className="flex gap-3">
      <input
        className="border p-3 rounded w-full"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask anything..."
      />

      <button
        className="bg-black text-white px-4 rounded"
        onClick={() => onSubmit(query)}
      >
        Research
      </button>
    </div>
  );
}