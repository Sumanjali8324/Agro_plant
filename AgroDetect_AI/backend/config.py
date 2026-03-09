import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    UPLOAD_DIR = "static/uploads"

    @classmethod
    def validate(cls):
        if not cls.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing in .env file")

os.makedirs(Config.UPLOAD_DIR, exist_ok=True)