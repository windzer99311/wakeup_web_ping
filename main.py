import asyncio
from contextlib import asynccontextmanager
from datetime import datetime, timezone

import httpx
from fastapi import FastAPI

TARGET_URL = "https://windzer007.alwaysdata.net/"
INTERVAL_SECONDS = 60

state = {
    "times_called": 0,
    "last_called": None,
    "last_status": None,
    "last_error": None,
}


async def ping_loop():
    async with httpx.AsyncClient(timeout=15) as client:
        while True:
            try:
                response = await client.get(TARGET_URL)
                state["last_status"] = response.status_code
                state["last_error"] = None
            except Exception as exc:
                state["last_status"] = None
                state["last_error"] = str(exc)
            finally:
                state["times_called"] += 1
                state["last_called"] = datetime.now(timezone.utc).isoformat()
            await asyncio.sleep(INTERVAL_SECONDS)


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(ping_loop())
    yield
    task.cancel()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return {
        "target": TARGET_URL,
        "times_called": state["times_called"],
        "last_called": state["last_called"],
        "last_status": state["last_status"],
        "last_error": state["last_error"],
    }
