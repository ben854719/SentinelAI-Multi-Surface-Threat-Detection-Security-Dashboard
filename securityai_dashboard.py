from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse

app = FastAPI()

@app.get("/security-dashboard")
def security_dashboard():
    return FileResponse("templates/index.html")
