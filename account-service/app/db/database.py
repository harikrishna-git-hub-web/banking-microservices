from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os
from dotenv import load_dotenv
load_dotenv(dotenv_path="D:/banking-microservices/account-service/.env")
DATABASE_URL=os.getenv("DATABASE_URL")
print("DB URL", DATABASE_URL)

engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base=declarative_base()
