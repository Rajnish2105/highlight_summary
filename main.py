from fastapi import FastAPI
from pydantic import BaseModel
from workflow import graph, GraphState

from hashlib import sha256
from cachetools import TTLCache
import threading

class RequestModel(BaseModel):
    article: str

CACHE = TTLCache(maxsize=5000, ttl=24 * 60 * 60)
CACHE_LOCK = threading.Lock()

app = FastAPI()

def get_cache_key(text: str)->str:
    return sha256(text.encode('utf-8')).hexdigest()

def normalize(text: str) -> str:
    return " ".join(text.split())

@app.post("/")
async def home(request: RequestModel):
    text = normalize(request.article)
    key = get_cache_key(text)

    with CACHE_LOCK:
        cached = CACHE.get(key)
    if cached:
        return cached

    state = GraphState(userinput=text)

    result = await graph.ainvoke(state)
    res = {"summary": result["summary"], "highlights": result["highlights"]}

    with CACHE_LOCK:
        CACHE[key] = res

    return res