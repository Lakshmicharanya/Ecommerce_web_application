
import mysql.connector as SQLC
import os
from dotenv import load_dotenv

load_dotenv()

def DatabaseConnection():
    try:
        db_config = SQLC.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE"),
            port=int(os.getenv("MYSQL_PORT", 3306))
        )
        return db_config

    except Exception as e:
        print("Database connection error:", e)
        raise
