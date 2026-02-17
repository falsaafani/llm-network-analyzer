# LLM Network Analyzer

AI-powered network traffic analysis using local LLMs. Upload PCAP files and get natural-language insights about your network traffic.

## Architecture

| Service        | Tech       | Port  |
|---------------|------------|-------|
| **UI**        | Streamlit  | 8501  |
| **API**       | FastAPI    | 8000  |
| **LLM Engine**| Ollama     | 11434 |

## Quick Start

```bash
# Clone and start
cp .env.example .env
docker compose up --build

# Open the UI
open http://localhost:8501
```

## Development

```bash
# Run individual services
docker compose up api
docker compose up ui
docker compose up llm-engine
```

## Project Structure

```
llm-network-analyzer/
├── ui/                 # Streamlit frontend
├── api/                # FastAPI backend
├── llm-engine/         # Ollama LLM service
├── shared/prompts/     # System prompts for analysis
└── tests/              # Test suite
```

## License

MIT
