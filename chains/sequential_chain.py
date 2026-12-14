from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

# First prompt

prompt1 = PromptTemplate.from_template(
    "Write a detailed report about {topic}."
)

# Second prompt

prompt2 = PromptTemplate.from_template(
    "Generate a 5-point summary from this report:\n{report}"
)

# Create sequential chain

chain = (
    prompt1
    | model
    | parser
    | prompt2
    | model
    | parser
)

result = chain.invoke({
    "topic": "Artificial Intelligence"
})

print(result)