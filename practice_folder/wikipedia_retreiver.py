from langchain_community.retrievers import BM25Retriever

from langchain_core.documents import Document

documents = [

    Document(
        page_content="Java supports object-oriented programming."
    ),

    Document(
        page_content="NullPointerException occurs when a null reference is used incorrectly."
    ),

    Document(
        page_content="Spring Boot simplifies application development."
    ),

    Document(
        page_content="MySQL is a relational database."
    ),

    Document(
        page_content="Python is widely used in artificial intelligence."
    )

]

retriever = BM25Retriever.from_documents(
    documents,
    k=1
)

results = retriever.invoke(
    "NullPointerException"
)

print(results[0].page_content)