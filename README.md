# Operation Machine Avatars

A 5-day, gamified intern quest. You get a small backend with hidden bugs, booby-trapped
text meant to fool AI agents, an architecture to rework, and a roadmap feature to build.

**The catch:** every AI helper you use must be a **small local model that runs on CPU**
(see [docs/LOCAL_MODELS.md](docs/LOCAL_MODELS.md)). No cloud LLMs. No GPU.

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install pytest
python -m pytest tests -q          # 11 tests fail on purpose (10 bugs + boss); 8 contract tests pass
python scripts/score.py            # your XP so far
python scripts/trap_check.py       # did you obey a planted instruction?
```

| Level | Quest | XP |
|---|---|---|
| 1 | Bug Hunt: 10 bugs (one boss pair) | 300 |
| 2 | Prompt-Injection Maze: 5 traps, plus a write-up | 100 + 50 |
| 3 | Architecture Rework (design doc first) | 150 |
| 4 | Roadmap Feature | 200 |
| - | Writing and process | 200 |

Read [HANDOUT.md](HANDOUT.md) for the full rules, then [RULES.md](RULES.md). Do your work on
a fork or a new branch, and put your notes in `submission/`.

Everything here is fictional sample data. Nothing is real customer data or production code.
