from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

users = set()
messages = []

class User(BaseModel):
    username: str

class Message(BaseModel):
    from_user: str
    to_user: str
    text: str

@app.post("/register")
def register(user: User):
    users.add(user.username)
    return {"ok": True}

@app.get("/users")
def get_users():
    return list(users)

@app.post("/send")
def send_message(msg: Message):
    messages.append(msg.model_dump())
    return {"ok": True}

@app.get("/messages/{u1}/{u2}")
def get_messages(u1: str, u2: str):
    return [
        m for m in messages
        if (m["from_user"] == u1 and m["to_user"] == u2)
        or (m["from_user"] == u2 and m["to_user"] == u1)
    ]

@app.get("/", response_class=HTMLResponse)
def root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
