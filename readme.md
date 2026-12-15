# Generative AI examples

A collection of small Python command-line examples that use LangChain and Google's Gemini models.

## Examples

| Script | Description |
| --- | --- |
| `main.py` | Sends a prompt asking Gemini to explain Generative AI, then prints the response and response metadata. |
| `DynamicPrompt.py` | Builds a prompt from subject and topic template variables and prints Gemini's explanation. |
| `SimpleConsoleBasedAiChatBot.py` | Runs a console chatbot that keeps the conversation in chat history. |
| `Mini_ai_interview_assistant.py` | Starts an interactive mock interview for a chosen topic, difficulty, and language. |
| `Semantic_search.py` | Indexes a PDF and searches it using Google's Gemini embedding model. |
| `DocumentChunkingPipeline.py` | Loads a PDF and splits its pages into chunks with metadata. |
| `youtube-RAG- Chatbot/app.py` | Runs a Streamlit chatbot that answers questions and summarizes a YouTube video's authorized transcript. |

The chatbot and interview assistant run until you enter `exit`.

To process a PDF, run `python DocumentChunkingPipeline.py` and enter its path when prompted.

## Requirements

- Python 3.10 or 3.11 (recommended for the current Chroma dependencies)
- A Google AI API key

## Setup

1. Clone the repository and open it in a terminal:

   ```powershell
   git clone https://github.com/Abhi-developerr/Generative-ai.git
   cd Generative-ai
   ```

2. Install Python 3.11, then create and activate a fresh virtual environment:

   ```powershell
   py install 3.11
   py -3.11 --version
   py -3.11 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If you already created a virtual environment with a newer Python version, use a
   new directory such as `.venv` rather than reusing that environment.

3. Install the dependencies:

   ```powershell
   pip install langchain-google-genai langchain-core python-dotenv langchain-community langchain-chroma langchain-text-splitters pypdf
   ```

4. Create a `.env` file in the project root and add your Google AI API key:

   ```dotenv
   GOOGLE_API_KEY=your_api_key_here
   ```

   Get an API key from Google AI Studio. Keep your key private and do not commit `.env`.

## Run an example

Run any script from the project root:

```powershell
python main.py
python DynamicPrompt.py
python SimpleConsoleBasedAiChatBot.py
python Mini_ai_interview_assistant.py
python Semantic_search.py
```

The chatbot asks for messages in the console. The interview assistant first asks for an interview topic, difficulty level, and language, then asks questions one at a time.

## Run the YouTube RAG chatbot

The YouTube chatbot uses Google Gemini for chat and embeddings. Install its dependencies and start the Streamlit app from the project folder:

```powershell
cd "youtube-RAG- Chatbot"
pip install -r requirements.txt
python -m streamlit run app.py
```

Create `youtube-RAG- Chatbot/.env` with your Google AI API key:

```dotenv
GOOGLE_API_KEY=your_api_key_here
# Optional: GOOGLE_MODEL=gemini-3.5-flash-lite
```

Open the Streamlit URL shown in the terminal, enter a YouTube URL or video ID, and process the video. The app fetches Hindi or English captions when available. You can also upload an authorized transcript JSON file; use videos and transcripts only when you have permission.

The app uses `gemini-3.5-flash-lite` for chat and `models/gemini-embedding-001` for transcript embeddings. Do not commit the `.env` file or share your API key.

## Configuration

All scripts load environment variables from `.env`. Chat examples use the `gemini-3.5-flash-lite` model, while `Semantic_search.py` uses Google's `gemini-embedding-001` embeddings. To use another Gemini chat model, change the `model` argument in the script you want to run.

In `main.py` and `DynamicPrompt.py`, you can edit the prompt's subject and topic to try a different explanation.
