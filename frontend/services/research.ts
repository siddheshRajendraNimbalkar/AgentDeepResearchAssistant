import { api } from "@/lib/api";
import { ResearchRequest } from "@/types/research";

export async function research(data: ResearchRequest) {
  const response = await api.post("/research", data);

  return response.data;
}