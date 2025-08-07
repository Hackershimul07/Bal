# AI Text Summarizer App

A simple AI-based web app built with Streamlit that summarizes long text using the OpenAI API (no heavy local ML installs).

## Features
- Summarize long text into concise summaries
- Adjustable summary length and creativity
- Works with your OpenAI API key

## Tech Stack
- Python 3.10+
- Streamlit
- OpenAI Python SDK

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If your system Python is externally managed and virtualenv creation is unavailable, you can try:

```bash
pip install --break-system-packages -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

App will be available at http://localhost:8501.

## API Key
- In the app sidebar, paste your `OPENAI_API_KEY` (recommended)
- Or set an environment variable before running:

```bash
export OPENAI_API_KEY=sk-...
```

Optional: set a custom model via `OPENAI_SUMMARY_MODEL` (default `gpt-4o-mini`).