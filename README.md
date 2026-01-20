# Article Summary & Highlights API

A fast, production-ready **Article Summary and Highlights Extractor** built with **FastAPI**, **LangGraph**, and **Groq LLMs**, using **uv** as the package manager. The service accepts raw article text and returns a concise summary along with key highlights.

Designed for **low latency**, **clean architecture**, and **easy deployment**.

---

## 🚀 Features

- 🧠 LLM-powered summarization using **Groq models**
- 🔗 Workflow orchestration with **LangGraph**
- ⚡ High‑performance API using **FastAPI + Uvicorn**
- 📦 Ultra-fast dependency management with **uv**
- 📄 JSON-based API (simple and frontend-friendly)

---

## 🧱 Tech Stack

- **Python 3.10+**
- **FastAPI** – API framework
- **LangGraph** – Workflow & state management
- **Groq LLM** – Summary & highlights generation
- **Uvicorn** – ASGI server
- **uv** – Package & environment manager

---

## 📂 Project Structure

```text
.
├── main.py            # FastAPI entry point
├── workflow.py          # LangGraph workflows
├── pyproject.toml     # Project & dependency definitions
├── uv.lock            # Locked dependencies (generated)
└── README.md
```

---

## ⚙️ Setup & Installation

### 1️⃣ Install uv

```bash
pip install uv
```

### 2️⃣ Install Dependencies

```bash
uv sync
```

---

## ▶️ Running the Server

Start the API using:

```bash
uv run uvicorn main:app
```

By default, the server runs at:

```
http://127.0.0.1:8000
```

---

## 📡 API Usage

### **POST /**

Extracts a summary and highlights from an article.

#### Request Headers

```
Content-Type: application/json
```

#### Request Body

```json
{
  "article": "Your article content goes here"
}
```

#### Example cURL

```bash
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{"article": "Large language models are transforming software development..."}'
```

#### Example Response

```json
{
  "summary": "A concise 50–60 word summary of the article.",
  "highlights": ["Key insight one", "Key insight two", "Key insight three"]
}
```

---

## 🧠 How It Works

1. **Input Validation** – FastAPI validates the request body
2. **LangGraph Workflow** – Article flows through summary & highlight nodes
3. **Groq LLM** – Generates structured output
4. **Response Serialization** – Clean JSON output returned
5. **Cached response** - Cached Response for consiquitive request storing for 24hr and 5000 entries

---

## 🔒 Environment Variables

Make sure your Groq API key is available:

GROQ_API_KEY=your_api_key_here

in your `.env` file at the root of the project.

---

## 📈 Performance Notes

- Optimized for **sub‑second responses** on average articles
- Stateless API (easy to scale horizontally)
- Compatible with caching layers if added later

---

## 🛣️ Roadmap (Optional)

- [ ] Caching with Redis
- [ ] Batch summarization
- [ ] Auth & rate limiting

---

## 🧑‍💻 Author

**Rajnish Chahar**

---

## 📜 License

MIT License — feel free to use, modify, and distribute.
