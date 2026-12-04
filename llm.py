import os
from dotenv import load_dotenv
from langchain_qroq import chatGroq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError ("Groq api key missing")

llm = chatGroq(
    api_key = api_key,
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    temperture = 0, 
    max_retries = 2
)

