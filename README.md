# LangChain Chat Assistant with Persistence

A simple, powerful chat assistant built with [LangChain](https://python.langchain.com/), [Ollama](https://ollama.com/), and [Streamlit](https://streamlit.io/). This project demonstrates how to run local Large Language Models (LLMs) with both a modern web interface and a command-line interface (CLI).

## Features

- **Local LLM Support**: Runs entirely locally using Ollama (no API keys required).
- **Dual Interfaces**: 
  - 🖥️ **Web UI (Streamlit)**: A modern, interactive chat interface with:
    - Streaming responses (typewriter effect).
    - Sidebar configuration for Model Name and System Prompt.
    - "Clear Chat" functionality.
    - **SQLite Persistence**: Chat history is saved to a local database and persists across reloads.
  - 💻 **CLI (Command Line)**: A terminal-based chat loop with **SQLite persistence** to save your conversation history.
- **Customizable Persona**: Easily change the system message to alter the AI's behavior.

## Prerequisites

- **Python 3.12+**
- **[Ollama](https://ollama.com/)**: Must be installed and running locally with at least one model pulled (e.g., `llama3`).

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd langchain-basic
   ```

2. **Install dependencies:**
   This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

   ```bash
   # Install dependencies (creates .venv)
   uv sync
   ```

   If you prefer using standard `pip` without `uv`:
   ```bash
   pip install langchain langchain-ollama langchain-community python-dotenv streamlit watchdog
   ```

3. **Environment Setup (Optional for CLI):**
   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and set your default model:
   ```env
   LLM_MODEL=llama3
   ```

## Usage

### 1. Running the Web Interface (Recommended)
Start the Streamlit app:
```bash
streamlit run app.py
```
This will open your browser to `http://localhost:8501`. 
- **Sidebar**: Enter your Ollama model name (e.g., `llama3`, `mistral`, `phi3`) and customize the System Message.
- **Chat**: Start typing to chat with your local AI!

### 2. Running the CLI
Run the Python script directly:
```bash
python main.py
```
Type your message and press Enter. Type `exit` or `quit` to stop.

## Troubleshooting

- **"Failed to load model"**: Ensure Ollama is running (`ollama serve` or the desktop app) and that you have pulled the specific model you are trying to use (e.g., `ollama pull llama3`).
- **Connection Errors**: Check if Ollama is accessible at `localhost:11434`.

## Project Structure

- `app.py`: Main Streamlit web application.
- `main.py`: Command-line interface implementation.
- `pyproject.toml`: Project configuration and dependencies.
