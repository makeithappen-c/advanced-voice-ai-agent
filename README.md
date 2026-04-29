# 🎙️ Advanced Voice AI Agent

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Deepgram](https://img.shields.io/badge/Deepgram-STT-13EF93?style=for-the-badge)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-412991?style=for-the-badge&logo=openai&logoColor=white)
![Cartesia](https://img.shields.io/badge/Cartesia-TTS-7C3AED?style=for-the-badge)
![SSE](https://img.shields.io/badge/SSE-Streaming-FF6F00?style=for-the-badge)

> A real-time, low-latency **Voice AI Agent** that listens, thinks, and speaks — combining **Deepgram** speech-to-text, **OpenAI GPT-4o** reasoning, and **Cartesia / Deepgram** text-to-speech into a single streaming pipeline served over **Server-Sent Events**.

---

## 🎯 Why This Project

Most "AI assistants" trade voice for typing. But the next wave of AI products — phone agents, voice copilots, accessibility tools, and customer-support automation — depends on **voice as a first-class interface**.

Building one that actually feels natural is hard:

- ⏱️ **Latency budget is brutal** — humans expect a response within ~800ms, or the conversation breaks
- 🔄 **Three streaming systems must agree** — STT, LLM, and TTS each introduce their own latency and need to chain together without buffering
- 🎙️ **Audio handling is unforgiving** — chunking, silence detection, and turn-taking all need to "just work"

This project tackles those challenges head-on — building a voice agent that's not just functional, but **fast enough to feel alive**.

---

## ✨ Key Features

- 🎤 **Streaming speech-to-text** with Deepgram — transcription as the user speaks
- 🧠 **GPT-4o reasoning** with conversation context
- 🔊 **Low-latency text-to-speech** via Cartesia / Deepgram for natural voice output
- 📡 **Server-Sent Events** for real-time, browser-friendly streaming
- ⚡ **Async FastAPI backend** — non-blocking pipeline for minimum latency
- 🌐 **Browser-based UI** — no app install, works in any modern browser
- 🔌 **Modular provider design** — swap STT/LLM/TTS providers without touching pipeline logic

---

## 🏗️ Architecture

```
   ┌──────────────────┐                   ┌──────────────────┐
   │  Browser (User)  │                   │  Browser (User)  │
   │   🎤 Microphone  │                   │   🔊 Speaker     │
   └────────┬─────────┘                   └─────────▲────────┘
            │ audio chunks                          │ SSE: audio + events
            │ (HTTP POST)                           │
            ▼                                       │
   ┌────────────────────────────────────────────────┴────────┐
   │                FastAPI Backend (async)                  │
   │                                                         │
   │   Audio In ──▶ Deepgram STT (streaming)                 │
   │                       │                                 │
   │                       ▼                                 │
   │                 OpenAI GPT-4o                           │
   │                  (streaming)                            │
   │                       │                                 │
   │                       ▼                                 │
   │              Cartesia / Deepgram TTS                    │
   │                  (streaming)                            │
   │                       │                                 │
   │                       ▼                                 │
   │           SSE stream ──────────────────────────────▶    │
   └─────────────────────────────────────────────────────────┘
```

The pipeline is fully streaming end-to-end — TTS audio starts playing **before** the LLM has finished generating, dramatically reducing perceived latency.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | FastAPI + Uvicorn | Async API server with SSE support |
| **STT** | Deepgram | Real-time streaming speech-to-text |
| **LLM** | OpenAI GPT-4o | Conversational reasoning |
| **TTS** | Cartesia / Deepgram | Streaming text-to-speech |
| **Streaming** | Server-Sent Events (SSE) | Real-time browser ← server delivery |
| **Frontend** | HTML / CSS / Vanilla JavaScript | Browser audio capture + SSE client |
| **Audio Capture** | Web Audio API + `MediaRecorder` | Mic input from browser |

---

## 📁 Project Structure

```
Advance-Voice-AI-Agent/
├── backend/
│   ├── main.py              # FastAPI app + SSE endpoint
│   ├── stt.py               # Deepgram streaming STT client
│   ├── llm.py               # OpenAI GPT-4o client + prompt management
│   ├── tts.py               # Cartesia / Deepgram TTS client
│   ├── pipeline.py          # End-to-end async voice pipeline
│   └── requirements.txt
├── frontend/
│   ├── index.html           # Main UI
│   ├── app.js               # Mic capture + SSE EventSource client
│   └── styles.css           # Styling
├── .gitignore
└── README.md
```

> File names are illustrative — adjust to match your actual structure.

---

## ⚡ Quickstart

### Prerequisites

- Python 3.11+
- Modern browser (Chrome, Edge, or Firefox)
- API keys for **Deepgram**, **OpenAI**, and **Cartesia** (or Deepgram TTS)

### 1. Clone & Setup Backend

```bash
git clone https://github.com/makeithappen-c/Advance-Voice-AI-Agent.git
cd Advance-Voice-AI-Agent/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate          # macOS / Linux
# venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in `backend/`:

```env
OPENAI_API_KEY=sk-...
DEEPGRAM_API_KEY=...
CARTESIA_API_KEY=...
```

### 3. Start the Backend

```bash
uvicorn main:app --reload --port 8000
```

You should see:

```
INFO: Uvicorn running on http://0.0.0.0:8000
INFO: Application startup complete.
```

### 4. Serve the Frontend

In a second terminal:

```bash
cd frontend
python -m http.server 3000
```

### 5. Open the App

Navigate to **http://localhost:3000** → grant microphone permission → start talking.

---

## 🧠 How It Works

### The Streaming Pipeline

```
1. User speaks ──────▶ Browser captures mic chunks via MediaRecorder
2. Browser sends ────▶ Audio POSTed to /converse endpoint
3. Backend streams ──▶ Audio → Deepgram (streaming STT)
4. Transcript ───────▶ Streamed to GPT-4o
5. GPT-4o tokens ────▶ Streamed in real-time to Cartesia / Deepgram TTS
6. TTS audio ────────▶ Streamed back to browser via SSE
7. Browser plays ────▶ Audio plays as it arrives — no waiting for full response
```

### Why SSE Instead of WebSocket

Server-Sent Events are perfect for this use case:

- ✅ **Unidirectional streaming** (server → client) is exactly what TTS audio output needs
- ✅ **HTTP-friendly** — works through proxies, firewalls, and load balancers without special config
- ✅ **Built-in reconnection** via the browser's native `EventSource` API
- ✅ **Simpler than WebSockets** — no handshake protocol to debug

The browser sends audio via standard HTTP POST and receives the streamed response over SSE.

### Key Latency Optimizations

- **Streaming everywhere** — no blocking on full STT, LLM, or TTS completion
- **Pipelined execution** — TTS starts synthesizing as soon as the first LLM tokens arrive
- **Conversation context** — message history kept compact to avoid bloated LLM prompts

---

## 🔑 API Keys Required

| Service | Where to get | Notes |
|---|---|---|
| OpenAI | [platform.openai.com](https://platform.openai.com/api-keys) | Pay-as-you-go, ~$0.01-0.05 per conversation turn |
| Deepgram | [deepgram.com](https://deepgram.com/) | Free tier with $200 credit |
| Cartesia | [cartesia.ai](https://cartesia.ai/) | Free tier available |

---

## 📊 What I Learned

- Designing **low-latency async pipelines** in Python with `asyncio` and FastAPI
- Working with **Deepgram's streaming STT** API and handling partial transcripts
- Streaming token-by-token from **OpenAI** and piping straight into TTS without buffering
- Building **SSE endpoints in FastAPI** with `sse-starlette` for real-time browser delivery
- Managing **audio buffers and chunking** in the browser without dropping frames
- **Latency budgeting** — measuring and trimming time-to-first-audio at every stage
- Debugging real-world streaming issues — buffering, chunk boundaries, dropped events

---

## 🔮 Future Enhancements

- [ ] Add **WebRTC** for sub-300ms round-trip latency
- [ ] Implement **interruption handling** — cancel TTS playback when user starts speaking
- [ ] Support **multiple voices/personas** with switchable system prompts
- [ ] Add **wake word detection** for hands-free activation
- [ ] Add **tool calling** — let the agent search the web, query databases, etc.
- [ ] Persist conversations with **long-term memory** (vector DB)
- [ ] Deploy to **AWS / GCP** with auto-scaling
- [ ] Add **observability** — track latency, token usage, and error rates per stage

---

## 👨‍💻 Author

**Jibran Siraj Nakhwa**
🎓 MS @ Rutgers University
📧 nakhwa.jibrann@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/your-linkedin) • [GitHub](https://github.com/makeithappen-c)

---

⭐ If this project sparked an idea or helped you, please give it a star!
