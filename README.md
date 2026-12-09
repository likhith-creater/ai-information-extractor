# AI Information Extractor 🤖

An LLM-powered application that extracts information from unstructured text and returns validated JSON.

## Features

- Extract name, email, phone, education, skills, experience and location.
- Uses a system prompt to guide extraction behaviour.
- Requests schema-constrained JSON from a local LLM.
- Validates the response with Pydantic.
- Displays results in a Streamlit interface.
- Downloads the extracted result as a JSON file.

## Technology

- Python
- Ollama
- Llama 3.2
- Pydantic
- Streamlit
- JSON Schema

## Requirements

- Python 3.10 or newer
- Ollama installed and running
- The `llama3.2` model downloaded

## Setup

### 1. Download the project

Extract the ZIP file and open the project folder in VS Code.

### 2. Create and activate a virtual environment (recommended)

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Install Ollama from https://ollama.com/.

Download the model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running. If needed, start it with:

```bash
ollama serve
```

### 5. Run the application

```bash
streamlit run main.py
```

Open the local address shown in your terminal (usually http://localhost:8501).

## Example input

```text
My name is Rahul Kumar. I am pursuing B.E. in Information Science.
I know Python, SQL and Machine Learning. I live in Bangalore.
```

The app returns the extracted fields as structured JSON.

## Project structure

```text
ai-information-extractor/
├── main.py
├── extractor.py
├── prompts.py
├── models.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How it works

1. The user pastes text into the Streamlit interface.
2. `prompts.py` supplies the system instructions.
3. `extractor.py` sends the instructions and user text to Ollama.
4. The Pydantic model generates the JSON schema used for the response format.
5. Pydantic validates the returned data.
6. Streamlit displays the result and provides a JSON download.

## Important notes

- This project runs the LLM locally through Ollama; it does not require a paid API key.
- The first model download requires an internet connection and sufficient disk space.
- Model outputs can still omit or misinterpret details. Review extracted information before using it.
- The application processes the text you provide. Avoid pasting sensitive personal information unless you are comfortable processing it locally.

## Learning outcomes

This project demonstrates system prompts, user prompts, JSON Schema, structured LLM outputs, Pydantic validation and local LLM integration.
