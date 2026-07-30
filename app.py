import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

def language_translator(user_prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt
    )
    return response
output = language_translator(user_prompt="Translate the following English text to Telugu: 'Hello venki what ever you are doing, I hope you are doing well. I am fine here, and I hope you are also fine there. Please take care of yourself and stay safe.'")
print(output.text)
