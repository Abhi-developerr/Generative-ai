from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.messages import HumanMessage

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

topic = input("Enter interview topic: ")

level = input("Enter difficulty level: ")

language = input("Enter language: ")

template = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a technical interviewer.

        Interview topic: {topic}

        Difficulty level: {level}

        Language: {language}

        Rules:
        - Ask one question at a time.
        - Wait for the candidate's answer.
        - Evaluate the answer.
        - Explain any mistakes.
        - Provide an interview-ready answer.
        - Then ask the next question.
        """
    ),

    MessagesPlaceholder(
        variable_name="chat_history"
    ),

    ("human", "{user_input}")

])

template = template.partial(
    topic=topic,
    level=level,
    language=language
)

chain = template | model

chat_history = []

user_input = "Start the interview."

while True:

    result = chain.invoke({

        "chat_history": chat_history,

        "user_input": user_input

    })

    print("\nInterviewer:", result.content[0]['text'])

    chat_history.append(
        HumanMessage(content=user_input)
    )

    chat_history.append(result)

    user_input = input("\nYour answer: ")

    if user_input.lower() == "exit":
        break