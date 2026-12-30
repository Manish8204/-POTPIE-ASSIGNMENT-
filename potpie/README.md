# AI Reflection Agent

[Open the interactive demo](https://manish8204-projects.radiantbrink128.chatgpt.site/#reflect)

Try the local planning workflow without an API key. For model-generated feedback follow the Python setup below.

Run locally with Python 3.12. Use a fresh virtual environment. In `backend` run

```sh
python -m pip install -r requirements.txt
python smoke.py
python -m uvicorn app.main:app --port 8000
```

In `frontend` run `python -m http.server 4173 --bind 127.0.0.1` and open http://127.0.0.1:4173.

Without OPENROUTER_API_KEY you get a labelled example from the local template. The optional model path sends the supplied description to OpenRouter and can incur charges. Keep keys in the backend environment only, use non-sensitive examples, and set OPENROUTER_MODEL to an available model that supports structured output. Use this app for practice and review the suggestions critically.
