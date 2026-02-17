import json
import os
from pathlib import Path

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "llama3")
PROMPTS_DIR = Path("/shared/prompts")


def _load_system_prompt() -> str:
    """Load the analysis system prompt from shared prompts."""
    prompt_file = PROMPTS_DIR / "analysis.txt"
    if prompt_file.exists():
        return prompt_file.read_text()
    return "You are a network security analyst. Analyze the following network traffic data and provide insights."


def analyze_traffic(parsed_data: dict) -> str:
    """Send parsed packet data to Ollama and return the analysis."""
    system_prompt = _load_system_prompt()
    user_message = (
        "Analyze this network capture:\n\n"
        f"Total packets: {parsed_data['total_packets']}\n"
        f"Protocols: {json.dumps(parsed_data['protocols'], indent=2)}\n"
        f"Unique conversations: {len(parsed_data['conversations'])}\n"
        f"Sample packets:\n" + "\n".join(parsed_data["packet_details"][:50])
    )

    resp = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": DEFAULT_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            "stream": False,
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"]
