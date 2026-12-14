from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Step 1: Create prompt template

prompt = PromptTemplate.from_template(
    "Generate 5 interesting facts about {topic}."
)

# Step 2: Initialize model

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# Step 3: Initialize parser

parser = StrOutputParser()

# Step 4: Create chain

chain = prompt | model | parser

# Step 5: Execute chain

result = chain.invoke({
    "topic": "Java"
})

print(result)

# print(type(result))

# print(chain.get_graph().print_ascii())