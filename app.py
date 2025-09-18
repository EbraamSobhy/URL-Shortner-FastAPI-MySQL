from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
import mysql.connector
import string, random
from pydantic import BaseModel

app = FastAPI()

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Sy5gGg3UJomPeF",
    database = "url_shortner"
)
cursor = db.cursor(dictionary=True)

class URLRequest(BaseModel):
    original_url: str

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


@app.get("/")
def Welcome():
    return {"message": "Hello from FastAPI"}

@app.post("/shorten")
def shorten_url(request: URLRequest):
    short_code = generate_short_code()

    # Save into DB
    try:
        cursor.execute("INSERT INTO urls (short_code, original_url) VALUES (%s, %s)",
            (short_code, request.original_url))
        db.commit()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"short_url": f"http://localhost:8000/{short_code}"}

@app.get("/{short_code}")
def redirect_to_url(short_code: str):
    cursor.execute("SELECT original_url FROM urls WHERE short_code = %s", (short_code,))
    result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(result["original_url"])