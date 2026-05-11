from dotenv import load_dotenv
import os

load_dotenv()

ACCOUNT_SERVICE_URL = os.getenv("ACCOUNT_SERVICE_URL")
TRANSACTION_SERVICE_URL = os.getenv("TRANSACTION_SERVICE_URL")