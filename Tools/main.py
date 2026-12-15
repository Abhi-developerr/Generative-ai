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



#############################################################################
#    @tool ke alawa StructuredTool.from_function() bhi use kar sakte hain.

# Ye especially useful hai jab existing function ko modify kiye bina tool banana ho.



# from langchain_core.tools import StructuredTool


# def calculate_area(length: float, width: float) -> float:

#     return length * width


# area_tool = StructuredTool.from_function(

#     func=calculate_area,

#     name="calculate_rectangle_area",

#     description="Calculate the area of a rectangle."

# )

# result = area_tool.invoke({

#     "length": 10,

#     "width": 5

# })

# print(result)


###############################################################################

# Tool Input Schema using Pydantic

# from pydantic import BaseModel, Field

# from langchain_core.tools import tool


# class MarksInput(BaseModel):

#     mathematics: int = Field(
#         ge=0,
#         le=100,
#         description="Mathematics marks out of 100"
#     )

#     programming: int = Field(
#         ge=0,
#         le=100,
#         description="Programming marks out of 100"
#     )


# @tool(args_schema=MarksInput)
# def calculate_percentage(
#     mathematics: int,
#     programming: int
# ) -> float:

#     """Calculate the percentage for two subjects."""

#     total = mathematics + programming

#     return total / 200 * 100


# result = calculate_percentage.invoke({

#     "mathematics": 80,

#     "programming": 90

# })

# print(result)