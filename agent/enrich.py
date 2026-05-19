import subprocess
import json

OLLAMA_PATH = r"C:\ollama\ollama.exe"
MODEL = "llama3.1:8b"

def enrich_with_llm(prompt):
    process = subprocess.Popen(
        [OLLAMA_PATH, "run", MODEL],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    output, err = process.communicate(prompt, timeout=300)

    if err:
        print("LLM stderr:", err)

    try:
        return json.loads(output)
    except json.JSONDecodeError:
        print("JSON parse failed. Raw output:")
        print(output)
        return {
            "pain_points": ["Parsing failed"],
            "trigger": "N/A",
            "email_opener": "N/A",
            "pitch_angle": "N/A"
        }
