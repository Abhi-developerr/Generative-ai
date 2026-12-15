from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def process_pdf(file_path):

    # Step 1: Validate file

    if isinstance(file_path, str):
        file_path = file_path.strip()
        if (
            len(file_path) >= 2
            and file_path[0] == file_path[-1]
            and file_path[0] in ("'", '"')
        ):
            file_path = file_path[1:-1]

    path = Path(file_path)

    if not path.is_file():

        raise FileNotFoundError(path)


    # Step 2: Load PDF

    loader = PyPDFLoader(

        str(path),

        mode="page"

    )

    documents = loader.load()


    # Step 3: Remove empty documents

    documents = [

        doc for doc in documents

        if doc.page_content.strip()

    ]


    # Step 4: Initialize text splitter

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=150,

        add_start_index=True

    )


    # Step 5: Split documents

    chunks = splitter.split_documents(documents)


    # Step 6: Add chunk IDs

    for index, chunk in enumerate(chunks):

        chunk.metadata["chunk_id"] = index

        chunk.metadata["chunk_length"] = len(
            chunk.page_content
        )


    # Step 7: Return processed documents

    return chunks


# Main program

file_path = input("Enter PDF file path: ")

chunks = process_pdf(file_path)

print("Total chunks:", len(chunks))

if chunks:

    print("\nFirst Chunk:")

    print(chunks[0].page_content)

    print("\nMetadata:")

    print(chunks[0].metadata)

    print("\nAverage chunk length:")

    print(
        sum(len(c.page_content) for c in chunks)
        / len(chunks)
    )