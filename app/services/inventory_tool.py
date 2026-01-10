import pandas as pd
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings
from functools import lru_cache

# 1. Caching Decorator
# This keeps the dataframe in memory so we don't read the disk every request
@lru_cache(maxsize=1)
def load_data():
    return pd.read_excel("data/inventory.xlsx")

def get_inventory_agent():
    # 2. Load from RAM (Fast!)
    df = load_data()
    
    # Using the Gemini 1.5 model as verified in your previous tests
    llm = ChatGoogleGenerativeAI(
        # model="gemini-1.5-flash",
        model="gemini-flash-lite-latest",
        temperature=0,
        google_api_key=settings.GOOGLE_API_KEY
    )
    
    return create_pandas_dataframe_agent(
        llm, 
        df, 
        verbose=True, 
        allow_dangerous_code=True
    )