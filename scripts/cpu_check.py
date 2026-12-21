"""Print the evidence evaluators need for the CPU-only rule. Paste into submission/MODEL_PROOF.md."""

import os
import platform
import shutil
import subprocess

print("platform:", platform.platform())
print("cpu cores:", os.cpu_count())
try:
    mem = [l for l in open("/proc/meminfo") if l.startswith("MemTotal")][0].split()[1]
    print("RAM GB:", round(int(mem) / 1048576, 1))
except OSError:
    print("RAM GB: unknown")
gpu = shutil.which("nvidia-smi") and subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True).stdout.strip()
print("NVIDIA GPU visible:", gpu or "none")
if gpu:
    print("WARNING: run with CUDA_VISIBLE_DEVICES='' and Ollama OLLAMA_NO_GPU / llama.cpp -ngl 0")
