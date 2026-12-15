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

# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI

# from langchain_core.tools import tool

# from langchain_core.messages import (
#     HumanMessage,
#     ToolMessage
# )

# load_dotenv()


# # Step 1: Create tool

# @tool
# def multiply(a: int, b: int) -> int:

#     """Multiply two integers."""

#     return a * b

# # Step 2: Initialize model

# model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# # Step 3: Bind tools

# model_with_tools = model.bind_tools([
#     multiply
# ])


# # Step 4: Prepare messages

# messages = [

#     HumanMessage(
#         content="Multiply 123 by 456 using the tool."
#     )

# ]


# # Step 5: First model invocation

# response = model_with_tools.invoke(messages)

# messages.append(response)


# # Step 6: Execute requested tools

# for tool_call in response.tool_calls:

#     if tool_call["name"] == "multiply":

#         result = multiply.invoke(
#             tool_call["args"]
#         )

#         tool_message = ToolMessage(

#             content=str(result),

#             tool_call_id=tool_call["id"],

#             name="multiply"

#         )

#         messages.append(tool_message)


# # Step 7: Generate final answer

# final_response = model.invoke(messages)

# print(final_response.content[0]['text'])


# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.tools import tool
# from langchain_core.messages import HumanMessage, ToolMessage

# load_dotenv()


# # Step 1: Create tools

# @tool
# def multiply(a: int, b: int) -> int:
#     """Multiply two integers."""
#     return a * b


# @tool
# def power(base: int, exponent: int = 2) -> int:
#     """Raise a base to the given exponent."""
#     return base ** exponent


# # Step 2: Initialize model

# model = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )


# # Step 3: Bind tools

# model_with_tools = model.bind_tools([
#     multiply,
#     power
# ])


# # Step 4: Create messages

# messages = [
#     HumanMessage(
#         content="""
#         Multiply 123 by 456 using the multiply tool.
#         Then use its result as the base of the power tool
#         with exponent 2.
#         """
#     )
# ]


# # Step 5: Tool calling loop

# while True:

#     response = model_with_tools.invoke(messages)

#     messages.append(response)

#     # Stop if no tool calls are required
#     if not response.tool_calls:
#         break

#     # Execute requested tools
#     for tool_call in response.tool_calls:

#         if tool_call["name"] == "multiply":

#             result = multiply.invoke(
#                 tool_call["args"]
#             )

#         elif tool_call["name"] == "power":

#             result = power.invoke(
#                 tool_call["args"]
#             )

#         else:
#             raise ValueError("Unknown tool")

#         print("Tool:", tool_call["name"])
#         print("Arguments:", tool_call["args"])
#         print("Result:", result)

#         tool_message = ToolMessage(
#             content=str(result),
#             tool_call_id=tool_call["id"],
#             name=tool_call["name"]
#         )

#         messages.append(tool_message)


# # Step 6: Print final response

# print(response.content)

###########################################################################################33

# @tool
# def add(a: int, b: int) -> int:

#     """Add two integers."""

#     return a + b


# @tool
# def subtract(a: int, b: int) -> int:

#     """Subtract the second integer from the first."""

#     return a - b


# @tool
# def multiply(a: int, b: int) -> int:

#     """Multiply two integers."""

#     return a * b


# @tool
# def divide(a: float, b: float) -> float:

#     """Divide the first number by the second."""

#     if b == 0:
#         raise ValueError("Cannot divide by zero.")

#     return a / b

# tools = [
#     add,
#     subtract,
#     multiply,
#     divide
# ]

# model_with_tools = model.bind_tools(tools)

# response = model_with_tools.invoke(
#     "Calculate 20 multiplied by 5."
# )

# print(response.tool_calls)