from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.tools import tool

from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)

load_dotenv()


@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


@tool
def subtract(a: int, b: int) -> int:
    """Subtract b from a."""
    return a - b


tools = [add, multiply, subtract]

registry = {
    t.name: t
    for t in tools
}


model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)

model_with_tools = model.bind_tools(tools)


def run_agent(question):

    messages = [

        SystemMessage(
            content="Use tools for arithmetic calculations."
        ),

        HumanMessage(content=question)

    ]

    max_iterations = 10

    for iteration in range(max_iterations):

        print(f"\nIteration: {iteration + 1}")

        # 1. Ask model to decide next operation

        response = model_with_tools.invoke(messages)

        messages.append(response)


        # 2. Check malformed tool requests

        if response.invalid_tool_calls:

            return "Model generated an invalid tool call."


        # 3. Check stopping condition

        if not response.tool_calls:

            return response.content


        # 4. Execute requested tools

        for call in response.tool_calls:

            name = call["name"]

            print("Tool:", name)

            print("Arguments:", call["args"])

            selected_tool = registry.get(name)

            if selected_tool is None:

                result = ToolMessage(
                    content="Unknown tool.",
                    tool_call_id=call["id"],
                    status="error"
                )

            else:

                try:

                    result = selected_tool.invoke(call)

                except Exception:

                    result = ToolMessage(
                        content="Tool execution failed.",
                        tool_call_id=call["id"],
                        status="error"
                    )


            # 5. Store observation

            messages.append(result)

            print("Result:", result.content)


    return "Agent reached its execution limit."


answer = run_agent(
    "Multiply 12 by 8, add 25, then subtract 10."
)

print("\nFinal answer:", answer)