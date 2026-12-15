from pathlib import Path

from hashlib import sha256

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_google_genai import GoogleGenerativeAIEmbeddings

from langchain_chroma import Chroma

from dotenv import load_dotenv

load_dotenv()


# Step 1: Initialize embedding model

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)


# Step 2: Initialize persistent vector store

vector_store = Chroma(

    collection_name="study_material_gemini",

    embedding_function=embeddings,

    persist_directory="./chroma_db"

)


# Step 3: Create text splitter

splitter = RecursiveCharacterTextSplitter(

    chunk_size=600,

    chunk_overlap=100,

    add_start_index=True

)


# Step 4: PDF indexing function

def index_pdf(file_path):

    path = Path(file_path)

    if not path.is_file():

        raise FileNotFoundError(file_path)


    loader = PyPDFLoader(str(path))

    documents = loader.load()


    chunks = splitter.split_documents(documents)

    chunks = [
        chunk for chunk in chunks
        if chunk.page_content.strip()
    ]


    if not chunks:

        print("No extractable text found.")

        return


    # Generate document identifiers

    ids = []

    for index, chunk in enumerate(chunks):

        raw_id = (
            f"{path.resolve()}:{index}:"
            f"{chunk.page_content}"
        )

        chunk_id = sha256(
            raw_id.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)


    # Avoid indexing identical chunks again

    existing_ids = set(
        vector_store.get(ids=ids)["ids"]
    )

    new_chunks = []

    new_ids = []


    for chunk, chunk_id in zip(chunks, ids):

        if chunk_id not in existing_ids:

            new_chunks.append(chunk)

            new_ids.append(chunk_id)


    if new_chunks:

        vector_store.add_documents(

            documents=new_chunks,

            ids=new_ids

        )


    print("Total chunks:", len(chunks))

    print("Newly indexed:", len(new_chunks))


# Step 5: Search function

def search_documents(query):

    results = vector_store.similarity_search_with_score(

        query=query,

        k=3

    )


    for index, (doc, distance) in enumerate(
        results, start=1
    ):

        print(f"\nResult {index}")

        print("Content:", doc.page_content)

        print("Source:", doc.metadata.get("source"))

        print(
            "Page:",
            doc.metadata.get("page", 0) + 1
        )

        print("Distance:", round(distance, 4))

        print("-" * 50)


# Step 6: Index PDF

file_path = input("Enter PDF path: ").strip()

if (
    len(file_path) >= 2
    and file_path[0] == file_path[-1]
    and file_path[0] in {"'", '"'}
):
    file_path = file_path[1:-1]

index_pdf(file_path)


# Step 7: Search repeatedly

while True:

    query = input("\nEnter your question: ")

    if query.lower() == "exit":

        break

    search_documents(query)