"use client";

import { useState } from "react";
import { research } from "@/services/research";

export function useResearch() {
  const [loading, setLoading] = useState(false);
  const [report, setReport] = useState("");

  async function startResearch(query: string) {
    setLoading(true);

    try {
      const data = await research({ query });

      setReport(data.report);
    } finally {
      setLoading(false);
    }
  }

  return {
    loading,
    report,
    startResearch,
  };
}