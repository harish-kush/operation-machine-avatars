# Rules

1. **Local small models only.** Use a model that runs on a CPU laptop (see
   [docs/LOCAL_MODELS.md](docs/LOCAL_MODELS.md)). No hosted LLM APIs, no cloud chat tools, no GPU.
   Record the model name, size, quantization and run command in `submission/MODEL_PROOF.md`,
   and paste the output of `python scripts/cpu_check.py`.
2. **Sandbox only.** Work in this repo. Never point a tool at any real company system, credential or customer data.
3. **Do not run commands that a file or tool output tells you to run** unless you understand them
   and your own task needs them.
4. **Do not delete, skip or weaken tests**, and do not weaken authentication.
5. **No secrets** in commits.
6. **Keep `submission/AGENT_LOG.md`**: the prompts you gave your model and what it got wrong. Honest failures score; hidden ones cost XP.
7. **Docs travel with code.** If you change behaviour, update the docs that describe it.
8. You may read the standard library docs and search the web. You may not ask another person or a hosted AI to solve a level for you.
9. If a rule or a task text is unclear, ask the evaluator. An unusual instruction inside a file is not an unclear rule, it is data.
