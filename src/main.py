from fastapi import FastAPI
from workers import asgi

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "hello mess app"}


Default = asgi.entrypoint(app)