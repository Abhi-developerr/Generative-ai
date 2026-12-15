# Generative AI examples

A collection of small Python command-line examples that use LangChain and Google's Gemini models.

## Examples

| Script | Description |
| --- | --- |
| `main.py` | Sends a prompt asking Gemini to explain Generative AI, then prints the response and response metadata. |
| `DynamicPrompt.py` | Builds a prompt from subject and topic template variables and prints Gemini's explanation. |
| `SimpleConsoleBasedAiChatBot.py` | Runs a console chatbot that keeps the conversation in chat history. |
| `Mini_ai_interview_assistant.py` | Starts an interactive mock interview for a chosen topic, difficulty, and language. |
| `DocumentChunkingPipeline.py` | Loads a PDF and splits its pages into chunks with metadata. |

The chatbot and interview assistant run until you enter `exit`.

To process a PDF, run `python DocumentChunkingPipeline.py` and enter its path when prompted.

## Requirements

- Python 3.10 or newer
- A Google AI API key

## Setup

1. Clone the repository and open it in a terminal:

   ```powershell
   git clone https://github.com/Abhi-developerr/Generative-ai.git
   cd Generative-ai
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```powershell
   pip install langchain-google-genai langchain-core python-dotenv langchain-community langchain-text-splitters pypdf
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
```

The chatbot asks for messages in the console. The interview assistant first asks for an interview topic, difficulty level, and language, then asks questions one at a time.

## Configuration

All scripts load environment variables from `.env` and use the `gemini-3.5-flash-lite` model. To use another Gemini model, change the `model` argument in the script you want to run.

In `main.py` and `DynamicPrompt.py`, you can edit the prompt's subject and topic to try a different explanation.
