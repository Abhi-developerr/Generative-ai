from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {subject} teacher"),
    ("human", "explain {topic} in simple terms")
])

prompt = template.invoke({"subject": "Generative AI", "topic": "Generative AI"})

result = model.invoke(prompt)
print(result.content)

print(result.response_metadata)

print(result.usage_metadata)

print(result.tool_calls)