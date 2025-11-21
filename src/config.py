import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN', '').strip("'\"")
PREFIX = os.getenv('PREFIX', '!')
OWNER_ID = os.getenv('OWNER_ID', '')

if not TOKEN:
    raise ValueError("TOKEN not found in .env file")