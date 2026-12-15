from pathlib import Path

import re

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv

from langchain_chroma import Chroma

from langchain_community.retrievers import (
    BM25Retriever
)

from langchain_classic.retrievers.ensemble import (
    EnsembleRetriever
)

load_dotenv()


# Step 1: Load PDF documents

documents = []

for path in Path("data").glob("*.pdf"):

    loader = PyPDFLoader(str(path))

    documents.extend(loader.load())


# Remove empty documents

documents = [

    doc for doc in documents

    if doc.page_content.strip()

]

if not documents:

    raise ValueError(
        "No extractable documents found."
    )


# Step 2: Split documents

splitter = RecursiveCharacterTextSplitter(

    chunk_size=600,

    chunk_overlap=100

)

chunks = splitter.split_documents(documents)


# Step 3: Assign unique chunk IDs

for index, chunk in enumerate(chunks):

    chunk.metadata["chunk_id"] = str(index)


print("Total chunks:", len(chunks))


# Step 4: Initialize embeddings

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)


# Step 5: Create vector store

vector_store = Chroma.from_documents(

    documents=chunks,

    embedding=embeddings,

    collection_name="placement_notes"

)


# Step 6: Create vector retriever

vector_retriever = vector_store.as_retriever(

    search_type="similarity",

    search_kwargs={"k": 5}

)


# Step 7: Create BM25 retriever

def preprocess(text):

    return re.findall(
        r"\w+",
        text.lower()
    )


bm25_retriever = BM25Retriever.from_documents(

    chunks,

    preprocess_func=preprocess,

    k=5

)


# Step 8: Create hybrid retriever

retriever = EnsembleRetriever(

    retrievers=[
        bm25_retriever,
        vector_retriever
    ],

    weights=[0.4, 0.6],

    id_key="chunk_id"

)


# Step 9: Search function

def search(query):

    results = retriever.invoke(query)

    # Select top 3 fused results

    results = results[:3]

    for index, doc in enumerate(results, start=1):

        print(f"\nResult {index}")

        print("Content:", doc.page_content)

        print("Source:", doc.metadata.get("source"))

        page = doc.metadata.get("page")

        if page is not None:

            print("Page:", page + 1)

        print("-" * 50)


# Step 10: Search loop

while True:

    query = input("\nEnter your question: ").strip()

    if query.lower() == "exit":

        break

    if not query:

        continue

    search(query)