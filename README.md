# Multi-Agent Research Assistant

A Deep Research Assistant inspired by OpenAI Deep Research using **Ollama**, **LangChain**, **LangGraph**, **FastAPI**, and **Next.js**.

## 🚀 Tech Stack

- Ollama
- LangChain
- LangGraph
- FastAPI
- Next.js
- Python Dotenv

## 🏗 Current Workflow

```text
                START
                  │
                  ▼
          Planner Agent
                  │
                  ▼
        Generate Research Tasks
                  │
          ┌───────┼────────┐
          ▼       ▼        ▼
    Research   Research  Research
     Worker      Worker    Worker
          └───────┼────────┘
                  ▼
          Reflection Agent
                  ▼
            Writer Agent
                  ▼
                 END
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/siddheshRajendraNimbalkar/AgentDeepResearchAssistant
cd backend
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start Ollama

```bash
ollama serve
```

Pull the required model:

```bash
ollama pull qwen3:8b
```

---

## 🔑 Environment Variables

Create a `.env` file.

```env
MODEL_NAME=qwen3:1.7b
BASE_URL=http://localhost:11434
TEMPERATURE=0

IS_OPENAI_API_KEY=false
OPENAI_API_KEY=""
OPENAI_MODEL = ""

# TAVILY
TAVILY_API_KEY=""

LANGCHAIN_TRACING_V2=true
LANGCHAIN_ENDPOINT='https://api.smith.langchain.com'
LANGCHAIN_API_KEY=''
LANGCHAIN_PROJECT='Multi-AgentDeepResearchAssistant'
```

---

## ▶️ Run

Run the LangGraph workflow:

```bash
python main:app --reload
```

---

## ✅ Implemented

- LLM Factory
- Planner Agent
- Web Research Agent
- Reflection Agent
- Writer Agent
- LangGraph Workflow
- Parallel Research Workers
- Structured Outputs (Pydantic)

---

## 🚧 Upcoming

- FastAPI Streaming API
- Next.js Frontend
- Academic Research Agent
- GitHub Research Agent
- PDF Research Agent
- Supervisor Agent
- RAG Support
- Report Export (PDF/Markdown)
- Conversation Memory
```
