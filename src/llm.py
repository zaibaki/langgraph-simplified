import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = init_chat_model("openai:gpt-4.1")