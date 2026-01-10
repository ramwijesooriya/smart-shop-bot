import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load your API key from the .env file
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("Error: GOOGLE_API_KEY not found in .env file")
else:
    genai.configure(api_key=api_key)
    print("--- Available Models for your Key ---")
    try:
        for m in genai.list_models():
            # Only show models that can generate text (chat)
            if 'generateContent' in m.supported_generation_methods:
                print(f"Name: {m.name}")
    except Exception as e:
        print(f"Error connecting to Google: {e}")