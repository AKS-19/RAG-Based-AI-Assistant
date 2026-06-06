# RAG-based chatbot

A RAG-based chatbot that lets students ask questions about course videos and get answers with exact timestamps so they can jump straight to the relevant part.

## How It Works

```
Video files → FFmpeg (MP3) → Whisper (transcription) → Embeddings → Query → LLM answer with timestamps
```

1. **`video_to_mp3.py`** — Converts video files to MP3 using FFmpeg
2. **`mp3_to_json.py`** — Transcribes audio using [Whisper](https://github.com/openai/whisper), splits into timed chunks, saves as JSON
3. **`preprocess_json.py`** — Generates embeddings for each chunk using `bge-m3` via Ollama, stores in a joblib dataframe
4. **`process_incoming.py`** — Takes a user question, finds the most relevant chunks via cosine similarity, sends them to an LLM (via Ollama) to generate a human-friendly answer with timestamps

## Stack

| Purpose | Tool |
|---|---|
| Speech-to-text | [OpenAI Whisper](https://github.com/openai/whisper) (`small` model) |
| Embeddings | `bge-m3` via [Ollama](https://ollama.com) |
| LLM | `llama3.2:1b` via Ollama |
| Similarity search | scikit-learn cosine similarity |

## Setup

```bash
# Install Python dependencies
pip install openai-whisper scikit-learn pandas numpy joblib requests

# Pull models in Ollama
ollama pull bge-m3
ollama pull llama3.2:1b
```

## Usage

```bash
# 1. Convert videos to audio
python video_to_mp3.py

# 2. Transcribe audio to JSON chunks
python mp3_to_json.py

# 3. Generate and store embeddings
python preprocess_json.py

# 4. Ask a question
python process_incoming.py
# > Ask a Question: where is the while loop explained?
```

## Notes

- Whisper transcribes Hindi audio and translates to English (`language="hi"`, `task="translate"`)
- Ollama must be running locally on port `11434` before preprocessing or querying
- Top 3 most similar chunks are retrieved per query
