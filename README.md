# Jarvis: Voice Assistant for Mac

A local, voice-controlled AI assistant for macOS. Speak (or type) a command, and Jarvis picks the right tool, runs it on your Mac and replies out loud. Risky actions need your approval first.

> v1 is complete. v2 (wake word, memory, more tools) is in progress.

## Demo

Demo video coming soon.

## Features

- Voice input with Whisper (mlx-whisper) and spoken replies in a British voice
- Local LLM (Qwen3 8B through Ollama), so your commands stay on your Mac
- Tool calling with LangGraph, 7 tools:
  - open an app
  - set the volume
  - take a screenshot
  - get the date and time
  - search the web
  - find files by name
  - compress a PDF
- Human approval: before a risky tool runs (PDF compression), Jarvis asks for a yes or no
- Web UI with a mic button, chat, Yes/No card and a Stop button
- Terminal mode for pure voice use

## How it works

1. Your voice is turned into text (Whisper).
2. The LLM reads the text and decides whether a tool is needed.
3. LangGraph runs the tool and sends the result back to the LLM.
4. For risky tools the graph pauses and waits for your approval.
5. Jarvis replies in text and voice.

Files:
- `agent.py`: tools, system prompt and the LangGraph agent
- `tools.py`: the Mac functions the tools call
- `jarvis.py`: terminal voice mode
- `server.py` and `index.html`: web UI

## Requirements

- A Mac with Apple Silicon (tested on an M-series Mac with 16 GB RAM)
- Python 3.12
- Ollama
- Ghostscript (for PDF compression)

## Setup

```bash
brew install python@3.12 ollama portaudio ffmpeg ghostscript
ollama pull qwen3:8b

git clone https://github.com/rishabhyadav0922007/jarvis-voice-assistant.git
cd jarvis-voice-assistant
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

Web UI (use Chrome or Safari):

```bash
python server.py
```

Open http://127.0.0.1:8000

Terminal voice mode:

```bash
python jarvis.py
```

Say "goodbye" to stop.

## Permissions

macOS will ask for microphone access. Screenshots need Screen Recording permission for your terminal app.

## Safety

- The web server only listens on 127.0.0.1 and blocks requests from other websites.
- Tool output is treated as information, not as instructions.
- Commands run as argument lists, never through a shell.

## Roadmap

- Wake word ("Hey Jarvis")
- Long-term memory
- More tools: calculator, timer, notes, PDF reading
- Installer for non-technical users

## Limitations

- macOS only
- Speech recognition can mishear file names
- An 8B model sometimes picks the wrong tool
