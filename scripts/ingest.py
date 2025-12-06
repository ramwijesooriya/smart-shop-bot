import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from app.core.config import settings

def ingest():
    print("Loading PDF...")
    loader = PyPDFLoader("data/policy.pdf")
    docs = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = splitter.split_documents(docs)

    print("Uploading to Pinecone...")
    embeddings = GoogleGenerativeAIEmbeddings(
        model=settings.EMBEDDING_MODEL,
        google_api_key=settings.GOOGLE_API_KEY
    )
    
    PineconeVectorStore.from_documents(
        split_docs, 
        embeddings, 
        index_name=settings.PINECONE_INDEX_NAME,
        namespace="shop_01" # SaaS: Separate data by Shop ID
    )
    print("Success!")

if __name__ == "__main__":
    ingest()