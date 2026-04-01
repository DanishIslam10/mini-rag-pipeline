from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 800,
        chunk_overlap = 100
    )
   
    splitted_documents = splitter.split_documents(docs)

    print(f"Document splitted:\n{splitted_documents}")
    print(f"Length of splitted docs:\n{len(splitted_documents)}")

    return splitted_documents