# Generative AI Example

A simple Python example that uses LangChain and Google's Gemini models to generate a plain-language explanation of Generative AI.

## Features

- Loads configuration from a local `.env` file
- Uses `ChatGoogleGenerativeAI` to call a Gemini model
- Uses `ChatPromptTemplate` to structure the system and user prompts
- Prints the model's response to the terminal

## Prerequisites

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

3. Install the required packages:

   ```powershell
   pip install langchain-google-genai langchain-core python-dotenv
   ```

4. Create a `.env` file in the project root and add your Google AI API key:

   ```dotenv
   GOOGLE_API_KEY=your_api_key_here
   ```

   Get an API key from Google AI Studio. Never commit `.env` or share your API key publicly.

## Usage

Run the example:

```powershell
python main.py
```

The script asks the configured Gemini model to explain Generative AI in simple terms and prints the response.

## How It Works

[main.py](./main.py) performs these steps:

1. Loads environment variables with `python-dotenv`.
2. Initializes `ChatGoogleGenerativeAI` with the configured model.
3. Creates a system and human prompt with `ChatPromptTemplate`.
4. Sends the prompt to Gemini and prints the generated content.

## Project Structure

```text
Generative-ai/
|-- main.py
|-- readme.md
|-- .env
|-- .gitignore
`-- venv/
```

## Customization

You can change the prompt by editing the subject and topic values in [main.py](./main.py):

```python
prompt = template.invoke({
    "subject": "Generative AI",
    "topic": "Generative AI"
})
```

To use a different Gemini model, update the `model` argument passed to `ChatGoogleGenerativeAI`.