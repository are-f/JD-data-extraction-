from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()
key = os.getenv("GOOGLE_API_KEY")

def get_structured_llm(schema):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=key,                        #type:ignore
        temperature=0                                                   
    )
    return llm.with_structured_output(schema)

