import urllib.request
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/ping")
def ping():
    req = urllib.request.Request(
        "https://windzer007.alwaysdata.net/",
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=15) as response:
        return {"status": response.status}
