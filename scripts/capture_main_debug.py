import subprocess
import os

env = os.environ.copy()
env["PYTHONPATH"] = "."

with open("main_pipeline_debug.txt", "w", encoding="utf-8") as f:
    result = subprocess.run(["python", "main.py"], env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    f.write("--- STDOUT ---\n")
    f.write(result.stdout)
    f.write("\n--- STDERR ---\n")
    f.write(result.stderr)

print("Main pipeline debug info saved to main_pipeline_debug.txt")
