import os
from dotenv import load_dotenv
from google import genai

# Load .env file
load_dotenv()

# Create Gemini Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
