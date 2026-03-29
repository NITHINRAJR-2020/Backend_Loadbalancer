from fastapi import FastAPI
from contextlib import asynccontextmanager
import httpx
server_url=['127.0.0.1:5000','127.0.0.1:5001','127.0.0.1:5002']

@asynccontextmanager
def lifespan(app:FastAPI):
    yield()
app=FastAPI()

