import os
import httpx
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

TARGET_URL = "https://windzer007.alwaysdata.net/"

@app.get("/api/ping")
async def ping_target(request: Request):
    # Verify Vercel Cron Secret if set in environment variables
    cron_secret = os.environ.get("CRON_SECRET")
    if cron_secret:
        auth_header = request.headers.get("authorization")
        if auth_header != f"Bearer {cron_secret}":
            raise HTTPException(status_code=401, detail="Unauthorized")

    try:
        async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
            response = await client.get(TARGET_URL)
            return {
                "ok": True,
                "target": TARGET_URL,
                "status_code": response.status_code,
            }
    except httpx.RequestError as exc:
        return {
            "ok": False,
            "target": TARGET_URL,
            "error": str(exc),
        }
