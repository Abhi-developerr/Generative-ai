from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableLambda
)

load_dotenv()

# Step 1: Initialize model and parser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

# Step 2: Create explanation prompt

explanation_prompt = PromptTemplate.from_template(
    """
    You are an expert computer science teacher.

    Explain {topic} from basics.

    Include:
    - Definition
    - Working
    - Practical example

    Use simple English.
    """
)

# Step 3: Create revision notes prompt

notes_prompt = PromptTemplate.from_template(
    """
    Generate short revision notes from
    the following explanation:

    {explanation}

    Focus on important placement interview points.
    """
)

# Step 4: Create interview questions prompt

questions_prompt = PromptTemplate.from_template(
    """
    Generate 5 frequently relevant interview-style
    questions with answers based on this explanation:

    {explanation}
    """
)

# Step 5: Create individual chains

explanation_chain = (
    explanation_prompt | model | parser
)

notes_chain = (
    notes_prompt | model | parser
)

questions_chain = (
    questions_prompt | model | parser
)

# Step 6: Create parallel chain

parallel_chain = RunnableParallel({

    "explanation": RunnablePassthrough(),

    "notes": notes_chain,

    "questions": questions_chain

})

# Step 7: Create formatting function

def format_result(data):

    return f"""
# Detailed Explanation

{data['explanation']}

# Quick Revision Notes

{data['notes']}

# Interview Questions and Answers

{data['questions']}
"""

# Step 8: Create complete workflow

final_chain = (

    explanation_chain

    | parallel_chain

    | RunnableLambda(format_result)

)

# Step 9: Receive user input

topic = input("Enter topic: ")

# Step 10: Execute workflow

result = final_chain.invoke({

    "topic": topic

})

print(result)