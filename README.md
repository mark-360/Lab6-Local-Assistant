# Lab 6 · Local Python Function Assistant

A Gradio app for turning a plain-English request into a Python function. FastAPI serves the page. The backend sends the request to the local Ollama model `qwen3:8b` and displays its answer as highlighted Python. The app never executes generated code.

## Run on Windows

Open Ollama. Open PowerShell in the extracted project folder that contains requirements.txt. These commands assume Python 3.11 is installed.

```powershell
ollama list
```

If qwen3:8b is missing, run `ollama pull qwen3:8b`. Then run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. The first generation can take longer while Ollama loads the model. Initial package installation and model download require internet access. Generation uses the local endpoint on port 11434.

## Example

The screenshot below shows the assistant generating a Python function that counts vowels in a string.

![Gradio app showing the count_vowels prompt and generated Python function](screenshot.png)
