#!/bin/bash
set -e

MODEL="${DEFAULT_MODEL:-llama3}"

# Start Ollama server in the background
ollama serve &

# Wait for Ollama to be ready
echo "Waiting for Ollama to start..."
until ollama list >/dev/null 2>&1; do
    sleep 1
done

# Pull the default model if not already present
echo "Pulling model: $MODEL"
ollama pull "$MODEL"

echo "LLM engine ready with model: $MODEL"

# Keep the server running in the foreground
wait
