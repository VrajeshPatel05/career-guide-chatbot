---
title: career-guide
app_file: app.py
sdk: gradio
sdk_version: 6.5.1
---
# Career Guide Chatbot

A conversational AI chatbot that guides users to choose the right career based on their skills, interests, and goals. The assistant (**Misty**) acts as a senior Career Guide and Strategic Growth Advisor, providing structured roadmaps, learning resources, and market data.

---

## About the App

- **Role:** Misty focuses strictly on career guidance—career paths, industry scope, global opportunities, and earning potential.
- **For every career path discussed, Misty provides:**
  - **Roadmap:** Step-by-step learning path from beginner to expert.
  - **Resources:** Learning URLs (official docs, Coursera, Udemy, etc.).
  - **Workflow:** A visual or text-based workflow of a typical project/day in that role.
  - **Market data:** Salary ranges (entry, mid, senior) and growth trends.
- **Behavior:** Stays professional, avoids non-career topics. When a question is outside its knowledge or career scope, it records it via a tool instead of guessing.
- **Tech:** Built with **Gradio** for the UI and the **OpenAI-compatible API** for the LLM. You can use **OpenRouter** (cloud, many models), **Ollama** (local, no API key), or any other OpenAI-compatible endpoint.

---

## Key Libraries

| Library | Purpose |
|--------|---------|
| **Gradio** | Web UI for the chat interface. |
| **python-dotenv** | Loads environment variables from a `.env` file (API keys, model settings). |
| **openai** | Official OpenAI Python client; used with an OpenAI-compatible base URL (e.g. OpenRouter) to send chat and tool calls. |

- **Python:** 3.12+

---

## Prerequisites

- **Python 3.12** or newer
- **One of:** an API key (e.g. [OpenRouter](https://openrouter.ai)) **or** [Ollama](https://ollama.com) running locally (no key required)

---

## Installation

1. **Clone the repository** (or download the project).

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   # source .venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -e .
   ```
   Or install from `pyproject.toml`:
   ```bash
   pip install gradio python-dotenv openai
   ```

---

## How to Get API Keys

The app is configured to use **OpenRouter** by default, which lets you use many models (OpenAI, Anthropic, Google, etc.) with one API key.

### OpenRouter (recommended)

1. Go to **[OpenRouter](https://openrouter.ai)** and sign up.
2. Open **Keys** (or **API Keys**) in the dashboard.
3. Create a new key and copy it (starts with `sk-or-v1-...`).
4. Set in your `.env`:
   - `API_KEY=<your-openrouter-key>`
   - `MODEL_URL=https://openrouter.ai/api/v1`
   - `MODEL_NAME` to any model id, e.g. `openai/gpt-4o-mini` or a free model like `openrouter/free`.

You can change provider order in the app’s `extra_headers` (e.g. Anthropic, OpenAI, Google) in the code; OpenRouter will route to the chosen model.

### Ollama (local models, no API key)

[Ollama](https://ollama.com) runs LLMs on your machine and exposes an OpenAI-compatible API. No account or API key is needed.

1. **Install Ollama**
   - **Windows / macOS:** Download from [ollama.com](https://ollama.com) and run the installer.
   - **Linux:** `curl -fsSL https://ollama.com/install.sh | sh`

2. **Start Ollama** (if it isn’t already running as a service). On first use it usually starts automatically; otherwise:
   ```bash
   ollama serve
   ```

3. **Pull a model** you want to use for the chatbot, e.g.:
   ```bash
   ollama pull llama3.2
   ollama pull mistral
   ollama pull qwen2.5
   ```
   List installed models: `ollama list`.

4. **Point the app at Ollama** in your `.env`:
   ```env
   MODEL_URL=http://localhost:11434/v1
   API_KEY=ollama
   MODEL_NAME=llama3.2
   ```
   Use the exact model name as shown by `ollama list` (e.g. `llama3.2`, `mistral`, `qwen2.5:7b`). Ollama often ignores `API_KEY`; you can set it to `ollama` or leave it if the client requires something.

5. **Run the app** as usual (`python app.py`). Chat requests will go to your local Ollama model.

**Notes:**
- Tool use (e.g. `record_unknown_query`) is supported only if the model supports function/tool calling; some Ollama models do not. If you see tool-related errors, try a model known for tool use (e.g. `llama3.2` with appropriate variant) or use OpenRouter for full tool support.
- For better career guidance quality, use a larger or instruction-tuned model (e.g. `llama3.2:latest`, `mistral`, `qwen2.5:7b`).

### Using another OpenAI-compatible API

If you use a different service (e.g. OpenAI directly, or another proxy):

- Set `MODEL_URL` to that service’s base URL (e.g. `https://api.openai.com/v1` for OpenAI).
- Set `API_KEY` to that service’s API key.
- Set `MODEL_NAME` to the model name that service expects (e.g. `gpt-4o-mini`).

---

## Environment Variables

Create a `.env` file in the project root with:

| Variable    | Description                    | Example                          |
|------------|--------------------------------|----------------------------------|
| `MODEL_URL`| Base URL of the chat API       | `https://openrouter.ai/api/v1` or `http://localhost:11434/v1` (Ollama) |
| `API_KEY`  | API key for the service (Ollama: use `ollama` or any placeholder) | Your OpenRouter key, or `ollama` for local |
| `MODEL_NAME` | Model identifier to use     | `openrouter/free`, `gpt-4o-mini`, or `llama3.2` (Ollama) |

**Example `.env` – OpenRouter (do not commit real keys):**

```env
MODEL_URL=https://openrouter.ai/api/v1
API_KEY=sk-or-v1-your-key-here
MODEL_NAME=openrouter/free
```

**Example `.env` – Ollama (local):**

```env
MODEL_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL_NAME=llama3.2
```

---

## Running the App

1. Ensure your `.env` is set (see above).
2. From the project root:
   ```bash
   python app.py
   ```
3. Open the URL shown in the terminal (e.g. `http://127.0.0.1:7860`) in your browser.
4. Chat with Misty about careers; ask for roadmaps, resources, and market data.

---

## Project Structure

```
career-guide-chatbot/
├── app.py           # Chat logic, Gradio UI, OpenAI-compatible client (OpenRouter, Ollama, etc.)
├── .env             # Your API keys and config (create this, do not commit)
├── pyproject.toml   # Project metadata and dependencies
└── README.md        # This file
```

---

## License

See the repository for license information.
