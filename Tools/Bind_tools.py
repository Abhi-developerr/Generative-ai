# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI

# from langchain_core.tools import tool

# load_dotenv()


# @tool
# def multiply(a: int, b: int) -> int:

#     """Multiply two integers."""

#     return a * b


# model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# model_with_tools = model.bind_tools([multiply])


# response = model_with_tools.invoke("Multiply 123 by 456 using the available tool.")

# print(response)

# tool_call = response.tool_calls[0]

# print(tool_call["name"])

# print(tool_call["args"])

# print(tool_call["id"])

# result = multiply.invoke(tool_call["args"])

# print(result)


########################################################################################

# complete example of using the tool binding feature with a custom tool and the Google Generative AI model. The code demonstrates how to define a simple multiplication tool, bind it to the model, and invoke it through a natural language prompt. The response from the model includes the tool call details, which can then be used to execute the tool and obtain the result.

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.tools import tool

from langchain_core.messages import (
    HumanMessage,
    ToolMessage
)

load_dotenv()


# Step 1: Create tool

@tool
def multiply(a: int, b: int) -> int:

    """Multiply two integers."""

    return a * b


# Step 2: Initialize model

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# Step 3: Bind tools

model_with_tools = model.bind_tools([
    multiply
])


# Step 4: Prepare messages

messages = [

    HumanMessage(
        content="Multiply 123 by 456 using the tool."
    )

]


# Step 5: First model invocation

response = model_with_tools.invoke(messages)

messages.append(response)


# Step 6: Execute requested tools

for tool_call in response.tool_calls:

    if tool_call["name"] == "multiply":

        result = multiply.invoke(
            tool_call["args"]
        )

        tool_message = ToolMessage(

            content=str(result),

            tool_call_id=tool_call["id"],

            name="multiply"

        )

        messages.append(tool_message)


# Step 7: Generate final answer

final_response = model.invoke(messages)

print(final_response.content[0]['text'])