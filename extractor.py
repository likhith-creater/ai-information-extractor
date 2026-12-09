import json

import ollama
from pydantic import ValidationError

from models import ExtractedInformation
from prompts import SYSTEM_PROMPT


def extract_information(user_text: str) -> ExtractedInformation:
    """Send text to the local LLM and validate its structured response."""
    schema = ExtractedInformation.model_json_schema()

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        format=schema,
        options={"temperature": 0},
    )

    content = response["message"]["content"]

    try:
        data = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError("The model did not return valid JSON.") from exc

    try:
        return ExtractedInformation.model_validate(data)
    except ValidationError as exc:
        raise ValueError(f"The model response did not match the schema: {exc}") from exc
