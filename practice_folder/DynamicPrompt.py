from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_output_tokens=100,
)

# topic = input("you :")
# language = input("language :")

# prompt = f"You are an expert {language} teacher. Explain {topic} in simple terms."

# result = model.invoke(prompt)
# print(result.content[0]['text'])

template = PromptTemplate(
    template="You are an expert {subject} teacher. Explain {topic} in simple terms.",
    input_variables=["subject", "topic"]
)
prompt = template.format(subject="Generative AI", topic="Generative AI")

model_response = model.invoke(prompt)
print(model_response.content[0]['text'])