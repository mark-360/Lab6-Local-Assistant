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

## Demonstrate and submit

1. Click the count_vowels example, then **Generate function**.
2. Read the generated code. Check that it handles uppercase vowels and returns zero on an empty string. Expected examples are count_vowels("Education") == 5 and count_vowels("") == 0.
3. Once the response appears, use Win + Shift + S to capture the title, model name, prompt and generated function together. Save it as screenshot.png beside this README.
4. Create a public GitHub repository. Upload app/main.py (preserving the app folder), requirements.txt, README.md and screenshot.png. Verify the files are visible when signed out.
5. Submit the public repository URL, the completed app/main.py and the working-app screenshot.
