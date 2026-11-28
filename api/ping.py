import httpx
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/ping")
async def ping():
    async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
        r = await client.get("https://windzer007.alwaysdata.net/")
        return {"status": r.status_code}
