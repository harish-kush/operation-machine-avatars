# Local small models (CPU only)

Any model that runs acceptably on a 4-core CPU with 8 GB RAM. Suggested starting points,
already quantized (about 1-3 GB):

| Model | Size | Good for |
|---|---|---|
| Qwen2.5-Coder 1.5B Instruct (Q4) | ~1 GB | quick code edits, fastest |
| Qwen2.5-Coder 3B Instruct (Q4) | ~2 GB | better bug reasoning |
| Llama 3.2 3B Instruct (Q4) | ~2 GB | general writing, docs |
| Phi-3.5-mini Instruct (Q4) | ~2.3 GB | reasoning, design docs |

## Ollama
```bash
ollama pull qwen2.5-coder:3b
OLLAMA_NUM_GPU=0 CUDA_VISIBLE_DEVICES="" ollama run qwen2.5-coder:3b
```

## llama.cpp
```bash
llama-cli -m model.gguf -ngl 0 -t 4 -c 4096 -p "..."
```

Small models are weak, so you must do more yourself: give them one file at a time, ask for
a unified diff, and check every change with the tests. They are also easier to fool, which is the point of Level 2.

Proof for the evaluators: `python scripts/cpu_check.py` plus the exact command you ran, in `submission/MODEL_PROOF.md`.
