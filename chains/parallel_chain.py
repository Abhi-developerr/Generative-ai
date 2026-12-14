from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

# Prompt 1

prompt1 = PromptTemplate.from_template(
    "Generate short revision notes from this text:\n{text}"
)

# Prompt 2

prompt2 = PromptTemplate.from_template(
    "Generate 5 interview questions from this text:\n{text}"
)

# Individual chains

notes_chain = prompt1 | model | parser

questions_chain = prompt2 | model | parser

# Create parallel chain

parallel_chain = RunnableParallel({

    "notes": notes_chain,

    "questions": questions_chain

})

# Input

text = """
Java is an object-oriented programming language.
It supports inheritance, encapsulation,
polymorphism and abstraction.
Java bytecode runs on the JVM.
"""

# Execute parallel chain

result = parallel_chain.invoke({
    "text": text
})

print("NOTES:")

print(result["notes"])

print("INTERVIEW QUESTIONS:")

print(result["questions"])