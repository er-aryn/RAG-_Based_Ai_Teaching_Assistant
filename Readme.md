# RAG-Based AI Teaching Assistant

🤖 An intelligent teaching assistant that helps students find specific topics in course videos using Retrieval-Augmented Generation (RAG), semantic search, and Large Language Models.

## Features

- **Audio Transcription**: Converts video/audio files to text using OpenAI Whisper
- **Semantic Search**: Creates embeddings using Ollama (BGE-M3 model)
- **Intelligent Retrieval**: Finds relevant video segments based on user queries
- **Context-Aware Responses**: Generates helpful answers with specific video timestamps using Qwen2.5 LLM

## Tech Stack

- **Python 3.x**
- **OpenAI Whisper API** - Audio transcription
- **Ollama** - Local LLM inference (BGE-M3 for embeddings, Qwen2.5 for generation)
- **Pandas & Scikit-learn** - Data processing and similarity search
- **Joblib** - Vector storage

## Prerequisites

1. **Python 3.8+** installed
2. **OpenAI API Key** - Get it from [OpenAI Platform](https://platform.openai.com/api-keys)
3. **Ollama** installed - [Download here](https://ollama.ai/)

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/er-aryn/RAG-_Based_Ai_Teaching_Assistant.git
cd RAG-_Based_Ai_Teaching_Assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up Ollama
```bash
# Start Ollama service
ollama serve

# In a new terminal, pull required models
ollama pull bge-m3
ollama pull qwen2.5:3b
```

### 4. Set up OpenAI API Key
```bash
# Set environment variable (Mac/Linux)
export OPENAI_API_KEY="your-api-key-here"

# Or for Windows
set OPENAI_API_KEY=your-api-key-here
```

## How to Use This RAG AI Teaching Assistant on Your Own Data

### Step 1: Collect Your Data
- Place all your video/audio files in the `rag_all_audios/` folder
- Supported formats: `.mp3`, `.wav`, `.m4a`, `.mp4`, `.flac`, `.ogg`, `.webm`
- File naming convention: `{number}_{title}.{extension}`
  - Example: `1_Introduction to Python.mp3`

### Step 2: Convert Audio to JSON with Timestamps
```bash
python mp3_to_json.py
```

**What it does:**
- Transcribes all audio files using OpenAI Whisper
- Creates timestamped segments with text
- Saves JSON files in `jsons/` folder
- Skips files larger than 25MB (API limit)

### Step 3: Generate Embeddings
```bash
python preprocess_json.py
```

**What it does:**
- Reads all JSON files from `jsons/` folder
- Creates vector embeddings for each text segment using BGE-M3
- Saves embeddings as `embeddings.joblib` for fast retrieval

### Step 4: Ask Questions!
```bash
python process_incoming.py
```

**What it does:**
- Prompts you to ask a question about the course content
- Finds the top 3 most relevant video segments using cosine similarity
- Generates a context-aware response with specific timestamps
- Directs you to the exact video and timestamp where the topic is explained

## Example Usage
```bash
$ python process_incoming.py
Ask a Question: How do I create a for loop in Python?

Response:
The topic of "for loops in Python" is covered in Video 5: "Python Basics - Loops" 
at timestamp 2:34 - 4:56. In this segment, the instructor explains the syntax of 
for loops and provides examples of iterating through lists and ranges. You can 
jump directly to that section to learn about for loops.
```

## Project Structure
```
RAG-_Based_Ai_Teaching_Assistant/
├── rag_all_audios/          # Place your audio/video files here
├── jsons/                   # Generated JSON transcriptions (auto-created)
├── embeddings.joblib        # Vector embeddings database (auto-created)
├── mp3_to_json.py          # Step 2: Audio transcription
├── preprocess_json.py      # Step 3: Create embeddings
├── process_incoming.py     # Step 4: Query interface
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## How It Works

1. **Transcription**: Audio is converted to text with timestamps using OpenAI Whisper
2. **Embedding Creation**: Each text segment is converted to a 1024-dimensional vector using BGE-M3
3. **Query Processing**: User questions are embedded and compared with stored vectors using cosine similarity
4. **Response Generation**: Top matching segments are fed to Qwen2.5 LLM to generate helpful, context-aware responses with specific timestamps

## Limitations

- Audio files must be under 25MB for OpenAI API
- Requires active internet for OpenAI API calls
- Requires Ollama running locally for embeddings and generation
- Best results with clear audio and structured course content

## Future Improvements

- [ ] Support for larger audio files (chunking)
- [ ] Multi-language support
- [ ] Web interface for easier interaction
- [ ] Conversation history and follow-up questions
- [ ] Export results to PDF/markdown

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## License

MIT License - feel free to use this project for your own purposes.

## Acknowledgments

- OpenAI Whisper for audio transcription
- Ollama for local LLM inference
- BGE-M3 for high-quality embeddings

## Author

**Aryan** - [GitHub](https://github.com/er-aryn)

---

⭐ If you find this project helpful, please give it a star!
