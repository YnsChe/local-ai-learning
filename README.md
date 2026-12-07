# Local AI Learning

A hands-on project exploring local LLMs and AI agent workflows in Python using Ollama.

## Current Functionality

- Interactive terminal chat loop (`main.py`)
- Agent turn handling (`agent.py`)
- Tool definitions and execution (`tools.py`)
- Ollama tool calling 
- Multi-turn conversation memory
- Error handling for Ollama connection and response failures
- Model: `qwen3.5:4b`

## Project Structure

```text
local-ai-learning/
├── main.py            # Chat loop / User input
├── agents.py          # Ollama call, tool handling, turn logic
├── tools.py           # Tool schema, definition and execution           
├── requirements.txt   # Required packages
└── README.md
```

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running locally
- Enough RAM/VRAM to run `qwen3.5:4b` - (in this project: Nvidia RTX4000 8GBVRAM)

## Setup

Clone the repository and navigate into the folder:
```bash
   git clone <https://github.com/YnsChe/local-ai-learning.git>
   cd "local-ai-learning"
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
To exit the chat type `exit` or press `Ctrl+C`
