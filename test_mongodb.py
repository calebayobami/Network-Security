import os
import certifi
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
uri = os.getenv("MONGODB_URL_KEY")

client = MongoClient(uri, tlsCAFile=certifi.where())

try:
    client.admin.command("ping")
    print("Connected")
except Exception as e:
    print(e)