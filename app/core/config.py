import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
    EMBEDDING_MODEL = "models/text-embedding-004" # Standardize model here

settings = Settings()