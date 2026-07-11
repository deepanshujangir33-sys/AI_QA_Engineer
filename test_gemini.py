"""
import os
from dotenv import load_dotenv

load_dotenv()

print(os.getenv("GOOGLE_API_KEY"))
"""

from root.config import client

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents="Say Hello"
    )

    print(response.text)

except Exception as e:
    print(e)
