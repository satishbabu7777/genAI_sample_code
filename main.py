import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("API_KEY")

model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite",
    google_api_key = api_key
)

response = model.invoke("capital of frnace")

print(response.text)