# Local AI swarm (Axiom Foundry AF-AI-046)

Five small AI models answer one question on your own PC. Four judges answer, the fifth (the head judge) compares them and tells you how many agree.
Nothing leaves your computer: the script only talks to Ollama at localhost:11434.

## Needs
- Windows, Mac or Linux with [Ollama](https://ollama.com) running
- Python 3.10 or newer (no pip installs)
- About 7 GB free disk for the 4 judges. Works on a 4 GB graphics card: the models take turns.

## Setup
```
ollama pull llama3.2:3b
ollama pull gemma3:1b
ollama pull phi4-mini
ollama pull smollm2:1.7b
ollama pull qwen3.5:4b
```

## Run
```
python swarm.py "How many hearts does an octopus have?"
```
The answer is also saved to `swarm_answer.md`.

## Honest limits
- Slower than asking one AI: five models load one after another.
- A swarm is not always right. When judges disagree, check a trusted source yourself.
- If qwen3.5:4b is slow on a 4 GB card, change `HEAD_JUDGE` to `qwen3.5:2b`.

MIT licence.
