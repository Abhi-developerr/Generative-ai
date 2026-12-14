from pathlib import Path

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    CSVLoader,
    JSONLoader,
    Docx2txtLoader
)


def load_document(file_path):

    path = Path(file_path)

    # Step 1: Validate file

    if not path.is_file():

        raise FileNotFoundError(
            f"File not found: {file_path}"
        )


    # Step 2: Identify file extension

    extension = path.suffix.lower()


    # Step 3: Select appropriate loader

    if extension == ".txt":

        loader = TextLoader(
            str(path),
            encoding="utf-8"
        )


    elif extension == ".pdf":

        loader = PyPDFLoader(
            str(path)
        )


    elif extension == ".csv":

        loader = CSVLoader(
            file_path=str(path),
            encoding="utf-8"
        )


    elif extension == ".json":

        loader = JSONLoader(
            file_path=str(path),
            jq_schema=".",
            text_content=False
        )


    elif extension == ".docx":

        loader = Docx2txtLoader(
            str(path)
        )


    else:

        raise ValueError(
            f"Unsupported file type: {extension}"
        )


    # Step 4: Load documents

    documents = loader.load()


    # Step 5: Return standardized objects

    return documents



# Main program

try:

    file_path = input("Enter file path: ")

    docs = load_document(file_path)

    print("Total documents:", len(docs))


    for index, doc in enumerate(docs, start=1):

        print("\nDocument:", index)

        print("Content:", doc.page_content[:200])

        print("Metadata:", doc.metadata)


except Exception as error:

    print("Error:", error)