from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl
import pymysql
import string, random

app = FastAPI()

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="url_shortener",
        cursorclass=pymysql.cursors.DictCursor
    )

class URLItem(BaseModel):
    url: HttpUrl

app.get("/")
def Welcome():
    return {"message": "Hello from FastAPI"}
