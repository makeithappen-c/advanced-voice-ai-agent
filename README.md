<div align="center">

# 🎙️ Advanced Voice AI Agent

### *Talk. Think. Act. — An intelligent voice-powered AI agent that listens, reasons, and responds in real time.*

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

<br/>

> A **production-grade, full-stack AI agent** that accepts real-time voice input, routes requests through a multi-agent orchestration layer, persists memory in SQLite, and responds with synthesized voice — all through a modern React interface.

<br/>

[🚀 Live Demo](#-demo) · [⚙️ Installation](#️-getting-started) · [🧠 Architecture](#-architecture) · [📁 Project Structure](#-project-structure) · [🤝 Contributing](#-contributing)

</div>

---

## ✨ Why This Project?

Most voice assistants are simple Q&A bots. This project goes further — it's a **fully autonomous AI agent** that can:

- 🧠 **Reason across multi-step tasks** using a layered agent system
- 🗃️ **Remember context** across conversation turns using SQLite persistence
- 🎤 **Accept voice input** and respond naturally in synthesized speech
- 🔌 **Execute real actions** — not just answer questions

This was built to demonstrate how modern AI systems can be deeply integrated into a real-time, interactive interface with both intelligence and memory.

---

## 🎬 Demo

> 🚧 *Add a screen recording or GIF walkthrough here*

```
User speaks → Voice captured in browser → FastAPI processes → Agent reasons →
Tool selected → Response generated → Voice synthesized → Played back to user
```

---

## 🧠 Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                        React Frontend (Vite)                      │
│                                                                  │
│   🎤 Voice Capture  ──►  App.jsx  ──►  UI Components            │
│                              │                                   │
│                         HTTP / WebSocket                         │
└──────────────────────────────┬───────────────────────────────────┘
                               │
┌──────────────────────────────▼───────────────────────────────────┐
│                        FastAPI Backend                            │
│                                                                  │
│  server.py  ──►  api.py  ──►  agent.py  ──►  agents.py          │
│                                  │                               │
│                            prompts.py                            │
│                                  │                               │
│                           db_driver.py                           │
│                                  │                               │
│                         auto_db.sqlite  (Persistent Memory)      │
└──────────────────────────────────────────────────────────────────┘
```

**Flow breakdown:**
1. 🎤 **Browser** captures user voice and sends audio to FastAPI
2. 🔀 **`api.py`** receives the request and dispatches to the agent layer
3. 🤖 **`agent.py` + `agents.py`** orchestrate which agent handles the task
4. 📝 **`prompts.py`** provides structured system prompts per agent type
5. 💾 **`db_driver.py`** reads/writes memory to `auto_db.sqlite`
6. 🔊 **Response** is synthesized and returned to the frontend

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| 🎨 Frontend | React + Vite + JSX | Voice UI & real-time rendering |
| ⚡ Backend | Python + FastAPI | API server & request routing |
| 🤖 AI Layer | OpenAI API | LLM reasoning + voice synthesis |
| 🗃️ Memory | SQLite | Persistent conversation context |
| 🌐 Communication | WebSocket + REST | Real-time audio data transfer |
| 🎨 Styling | CSS Modules | Component-scoped styles |

---

## 📁 Project Structure

```
advanced-voice-ai-agent/
│
├── 📂 backend/
│   ├── 🤖 agent.py          # Core single-agent logic & decision making
│   ├── 🧠 agents.py         # Multi-agent orchestration & routing
│   ├── 🌐 api.py            # FastAPI route definitions & handlers
│   ├── 🚀 server.py         # Server entry point & WebSocket setup
│   ├── 📝 prompts.py        # System prompts & agent templates
│   ├── 💾 db_driver.py      # SQLite interface & query helpers
│   ├── 🗃️ auto_db.sqlite    # Persistent memory store
│   └── 📋 requirements.txt  # Python dependencies
│
└── 📂 frontend/
    ├── 📂 src/
    │   ├── 📂 components/   # Reusable React UI components
    │   ├── 🎯 App.jsx        # Root component & state management
    │   ├── 🎨 App.css        # Global component styles
    │   ├── 🎨 index.css      # Base styles & CSS variables
    │   └── 🚀 main.jsx       # React entry point
    ├── 📄 index.html         # HTML shell
    ├── ⚙️ vite.config.js     # Vite build configuration
    └── 📦 package.json       # Node.js dependencies
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:

- ✅ Python **3.10+**
- ✅ Node.js **18+**
- ✅ An **OpenAI API key** — [Get one here](https://platform.openai.com/api-keys)

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/makeithappen-c/advanced-voice-ai-agent.git
cd advanced-voice-ai-agent
```

---

### 2️⃣ Backend Setup

```bash
# Navigate to backend
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Set your OpenAI API key
export OPENAI_API_KEY=your_api_key_here   # Linux/Mac
# OR
set OPENAI_API_KEY=your_api_key_here      # Windows

# Start the server
python server.py
```

> ✅ Backend will run on `http://localhost:8000`

---

### 3️⃣ Frontend Setup

```bash
# Open a new terminal and navigate to frontend
cd frontend

# Install Node dependencies
npm install

# Start the development server
npm run dev
```

> ✅ Frontend will be live at `http://localhost:5173`

---

## 🔑 Key Features

| Feature | Description |
|---|---|
| 🎤 **Real-time Voice Input** | Browser-based microphone capture — no extra software needed |
| 🤖 **Multi-Agent Orchestration** | Specialized agents handle different types of tasks intelligently |
| 🧠 **Persistent Memory** | SQLite stores and retrieves conversation context across sessions |
| 🔊 **Voice Synthesis** | Natural language responses converted back to speech |
| ⚡ **FastAPI Backend** | High-performance async backend with WebSocket support |
| ⚛️ **Modern React UI** | Component-based UI built with Vite for fast development |
| 📝 **Prompt Engineering** | Structured system prompts per agent for optimal LLM responses |
| 🔌 **Modular Design** | Clean separation of concerns — easy to extend and maintain |

---

## 🗺️ Roadmap

- [x] Core voice input/output pipeline
- [x] Multi-agent routing layer
- [x] SQLite memory persistence
- [x] React frontend with real-time updates
- [ ] 🔐 User authentication & session management
- [ ] ☁️ Cloud deployment (Render + Vercel)
- [ ] 🎭 Multiple voice personas
- [ ] 📊 Conversation history dashboard
- [ ] 🔌 Plugin system for custom tools
- [ ] 📱 Mobile-responsive UI

---

## 🤝 Contributing

Contributions are welcome! Here's how to get started:

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/advanced-voice-ai-agent.git

# Create a feature branch
git checkout -b feature/your-feature-name

# Make your changes and commit
git commit -m "Add: your feature description"

# Push and open a Pull Request
git push origin feature/your-feature-name
```

Please make sure your code is clean, documented, and tested before submitting a PR.

---

## ⚠️ Common Issues

| Problem | Fix |
|---|---|
| `OPENAI_API_KEY` not found | Ensure the env variable is exported in the same terminal session |
| Port 8000 already in use | Kill the process or change the port in `server.py` |
| Microphone not detected | Allow microphone access in your browser settings |
| SQLite error on startup | Delete `auto_db.sqlite` — it will be recreated automatically |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

You're free to use, modify, and distribute this project. Attribution is appreciated! 🙌

---

<div align="center">

## 👨‍💻 Built by Me

*Passionate about building intelligent systems that feel human.*

[![GitHub](https://img.shields.io/badge/GitHub-makeithappen-c-181717?style=for-the-badge&logo=github)](https://github.com/makeithappen-c)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/YOUR_LINKEDIN_HERE)

<br/>

⭐ **If this project helped you, please give it a star!** ⭐

</div>
