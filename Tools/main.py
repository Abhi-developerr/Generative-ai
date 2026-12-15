from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:

    """Multiply two integers and return their product."""

    return a * b


# result = multiply.invoke({
#     "a": 5,
#     "b": 4
# })

# print(result)

# results = multiply.batch([

#     {"a": 2, "b": 3},

#     {"a": 4, "b": 5},

#     {"a": 6, "b": 7}

# ])

# print(results)