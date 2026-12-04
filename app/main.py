"""Local Python function assistant for Lab 6."""
import os
import re

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

import gradio as gr
import requests
from fastapi import FastAPI

MODEL = "qwen3:8b"
ENDPOINT = "http://127.0.0.1:11434/api/generate"
EXAMPLE = (
    "Write a Python function named count_vowels(text) that counts a, e, i, o, u "
    "case-insensitively. An empty string should return 0. Include a short docstring."
)


def generate_function(prompt: str) -> str:
    prompt = (prompt or "").strip()
    if not prompt:
        raise gr.Error("Describe the function you want to generate.")

    payload = {
        "model": MODEL,
        "system": "Write the requested Python function. Return only Python source code.",
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options": {"temperature": 0.1, "num_predict": 1024},
    }
    try:
        response = requests.post(ENDPOINT, json=payload, timeout=(5, 300))
        if response.status_code == 404:
            raise gr.Error(f"Install the model with: ollama pull {MODEL}")
        response.raise_for_status()
        result = response.json()
    except requests.Timeout as exc:
        raise gr.Error("Generation timed out. Try a shorter request.") from exc
    except requests.ConnectionError as exc:
        raise gr.Error("Open Ollama on this computer and try again.") from exc
    except (requests.RequestException, ValueError) as exc:
        raise gr.Error(f"Ollama could not complete the request: {exc}") from exc

    if result.get("done_reason") == "length":
        raise gr.Error("The output limit was reached. Ask for a smaller function.")
    code = (result.get("response") or "").strip()
    if not code:
        raise gr.Error("Ollama returned an empty response. Try again.")
    fenced = re.fullmatch(r"```(?:python|py)?\s*\n(.*?)\n```", code, re.DOTALL)
    return fenced.group(1) if fenced else code


gui = gr.Interface(
    fn=generate_function,
    inputs=gr.Textbox(label="Function request", lines=3, placeholder=EXAMPLE),
    outputs=gr.Code(label="Generated Python function", language="python"),
    examples=[[EXAMPLE]],
    cache_examples=False,
    title="Local Python Function Assistant",
    description=f"Describe a Python function. {MODEL} generates it locally with Ollama.",
    submit_btn="Generate function",
    flagging_mode="never",
)
app = gr.mount_gradio_app(FastAPI(title="Lab 6 Local Assistant"), gui, path="/")
