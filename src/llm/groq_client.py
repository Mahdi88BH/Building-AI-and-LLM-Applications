from config import groq_api_key
from langchain_groq import ChatGroq


class Groq_Chat_Model:
    def __init__(self, model_type):
        self.api = groq_api_key
        self.model_type = model_type

    def get_model(self):
        chat_model = ChatGroq(
            model="openai/gpt-oss-120b"
        )

        return chat_model