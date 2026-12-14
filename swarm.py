"""Local AI swarm: 4 small models answer, 1 head judge compares. Ollama only, nothing leaves your PC.
Usage:  python swarm.py "How many hearts does an octopus have?"
Built for a 4 GB graphics card: models take turns (keep_alive 0 = unload after each answer)."""
import json, sys, time, urllib.error, urllib.request

OLLAMA = "http://localhost:11434/api/chat"
TEAM = ["llama3.2:3b", "gemma3:1b", "phi4-mini", "smollm2:1.7b"]   # 4 judges, 4 different makers
HEAD_JUDGE = "qwen3.5:4b"                                              # the 5th model compares

def ask(model, prompt, think=None):
    body = {"model": model, "stream": False, "keep_alive": 0,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"temperature": 0.2, "num_predict": 400, "num_ctx": 4096}}
    if think is not None:
        body["think"] = think
    req = urllib.request.Request(OLLAMA, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            text = json.load(r)["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama said no to {model}: {e.read().decode(errors='ignore')}\nDid you run: ollama pull {model}")
    except urllib.error.URLError:
        sys.exit("Can't reach Ollama. Open the Ollama app first (llama icon in the taskbar).")
    return text, time.time() - t

def main():
    if len(sys.argv) < 2:
        sys.exit('Type a question in quotes, e.g. python swarm.py "How many hearts does an octopus have?"')
    q = " ".join(sys.argv[1:])
    answers = []
    for i, m in enumerate(TEAM, 1):
        print(f"[{i}/5] {m} is thinking...", flush=True)
        a, s = ask(m, q + "\nAnswer in 3 sentences or fewer.")
        answers.append((m, a))
        print(f"      done in {s:.0f} s\n{a}\n", flush=True)
    board = "\n\n".join(f"Judge {i} ({m}):\n{a}" for i, (m, a) in enumerate(answers, 1))
    print(f"[5/5] Head judge {HEAD_JUDGE} is comparing...", flush=True)
    final, s = ask(HEAD_JUDGE, (
        f"Question: {q}\n\nFour small AI judges answered:\n\n{board}\n\n"
        "Compare them. Write the best final answer in 3 sentences or fewer. "
        "Then write AGREE: x of 4 and name any judge that disagreed. "
        "If they disagree, say what the person should check."), think=False)
    print(f"      done in {s:.0f} s\n\n=== SWARM ANSWER ===\n{final}")
    with open("swarm_answer.md", "w", encoding="utf-8") as f:
        f.write(f"# {q}\n\n{board}\n\n## Head judge ({HEAD_JUDGE})\n{final}\n")
    print("\nSaved: swarm_answer.md")

if __name__ == "__main__":
    main()
