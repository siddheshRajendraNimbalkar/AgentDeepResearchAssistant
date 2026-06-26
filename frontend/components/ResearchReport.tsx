"use client";

import ReactMarkdown from "react-markdown";

interface Props {
  report: string;
}

export default function ResearchReport({ report }: Props) {
  return (
    <div className="prose max-w-none mt-8">
      <ReactMarkdown>{report}</ReactMarkdown>
    </div>
  );
}