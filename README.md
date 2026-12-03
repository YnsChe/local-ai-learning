# Local AI Learning

A hands-on learning project exploring local LLMs and AI agents with Python and Ollama.

## Current functionality

The initial version sends a prompt to a locally hosted model and prints its response.

- Python-to-Ollama integration
- Model: `qwen3.5:4b`
- No tool calling or agent workflows yet

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running
- Enough memory to run the model; performance depends on your hardware

## Run

Make sure Ollama is running, then execute:

```bash
python main.py
```

The program asks the model:

> Explain what an AI agent is in 3 sentences.

The response appears in the terminal. The first request may take longer while the model loads.