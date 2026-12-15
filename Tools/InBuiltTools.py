# from langchain_community.tools import WikipediaQueryRun

# from langchain_community.utilities import (
#     WikipediaAPIWrapper
# )

# api_wrapper = WikipediaAPIWrapper(
#     top_k_results=2,
#     doc_content_chars_max=2000
# )


# wikipedia_tool = WikipediaQueryRun(
#     api_wrapper=api_wrapper
# )


# result = wikipedia_tool.invoke(
#     "Java programming language"
# )

# print(result)

# from langchain_community.tools import (
#     DuckDuckGoSearchRun
# )
# from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

# search_tool = DuckDuckGoSearchRun(
#     api_wrapper=DuckDuckGoSearchAPIWrapper(backend="duckduckgo")
# )

# result = search_tool.invoke(

#     "Spring Boot official documentation"

# )

# print(result)