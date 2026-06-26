"use client";

import ChatInput from "@/components/ChatInput";
import ResearchReport from "@/components/ResearchReport";
import { useResearch } from "@/hooks/useResearch";

export default function Home() {
  const { loading, report, startResearch } = useResearch();

  return (
    <main className="max-w-5xl mx-auto p-10">
      <h1 className="text-4xl font-bold mb-8">
        Multi-Agent Research Assistant
      </h1>

      <ChatInput onSubmit={startResearch} />

      {loading && (
        <p className="mt-6">
          Researching...
        </p>
      )}

      {report && (
        <ResearchReport report={report} />
      )}
    </main>
  );
}