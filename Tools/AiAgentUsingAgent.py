from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain.agents import create_agent

from langchain.tools import tool

load_dotenv()


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b



model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


agent = create_agent(

    model=model,

    tools=[multiply, add],

    system_prompt=(
        "You are a calculator assistant. "
        "Use tools for arithmetic operations."
    )

)


result = agent.invoke({

    "messages": [

        {
            "role": "user",
            "content": (
                "Multiply 12 by 8, "
                "then add 25 to the result."
            )
        }

    ]

})

print(result["messages"][-1].content[0])