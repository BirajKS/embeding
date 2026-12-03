from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

load_dotenv()

def build_vector_store(chunks):
    embeddings= OllamaEmbeddings(model="nomic-embed-text")
    vector_store= InMemoryVectorStore.from_texts(
        texts= [chunk.page_content for chunk in chunks],
        embedding=embeddings,
    )
    return vector_store

if __name__== "_maain_":
    chunks= split_text(load_pdf(sample.pdf/Abdul Kabir Khan - Professional Resume.pdf))
    store= build_vector_store(chunks)
    print(store)