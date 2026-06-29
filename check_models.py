import os
from dotenv import load_dotenv
from google import genai

# Explicitly load the .env file
load_dotenv()

# Get the key from the environment variable
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("Error: GOOGLE_API_KEY not found in environment!")
else:
    client = genai.Client(api_key=api_key)
    print("Available models:")
    for model in client.models.list():
        print(f"- {model.name}")