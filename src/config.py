import os
from dotenv import load_doten

load_dotenv()

groq_api_key = os.getenv('GROQ_API_KEY')
gemini_api_key = os.getenv('GEMINI_API_KEY')


print('Groq API Key Found ', 'Yes' if groq_api_key else 'No')
print('Gemini API Key Found ', 'Yes' if gemini_api_key else 'No')