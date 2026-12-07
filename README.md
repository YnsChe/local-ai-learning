# Local AI Learning

A hands-on project exploring local LLMs and AI agent workflows in Python using Ollama.

## Current Functionality

- Interactive terminal chat loop (`main.py`) connected to a local Ollama model
- Multi-turn conversation memory
- **Tool Calling:** Integration of Python functions allowing the AI to interact with the system (e.g., fetching current system time)
- Model: `qwen3.5:4b`


## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running locally
- Enough RAM/VRAM to run `qwen3.5:4b` - (in this project: Nvidia RTX4000 8GBVRAM)

## Setup

Clone the repository and navigate into the folder:
```bash
   git clone <https://github.com/YnsChe/local-ai-learning.git>
   cd "local-a-learning"
```

Install dependencies and pull the model:
```bash
    pip install -r requirements.txt
    ollama pull qwen3.5:4b
```

## Run
Make sure Ollama is Running, then start the chatloop:
```bash
pyhton main.py
```
To exit the chat type `exit`
