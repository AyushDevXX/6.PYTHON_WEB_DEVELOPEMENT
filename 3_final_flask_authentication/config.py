from dotenv import load_dotenv
import os
load_dotenv()

class config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    MYSQL_HOST = os.getenv("HOST")
    MYSQL_USER = os.getenv("USER")
    MYSQL_PASSWORD = os.getenv("PASSWORD")
    MYSQL_DB = os.getenv("DATABASE")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")


print(config.SECRET_KEY) 