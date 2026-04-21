#!/usr/bin/env python3
"""
Horizon Outlook Web App — v4.2 (iOS-friendly)
FastAPI + clean responsive frontend optimized for iPhone/iPad
Run with: uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, Request, BackgroundTasks
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
import subprocess
import os
import json
from datetime import datetime
import shutil

app = FastAPI(title="Strategic Horizon Outlook", version="4.2")

BASE_DIR = Path(__file__).parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = Path("/home/workdir/artifacts")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# Ensure output dir exists
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "version": "4.2",
        "last_run": datetime.now().strftime("%Y-%m-%d %H:%M")
    })

@app.post("/run-outlook")
async def run_outlook(background_tasks: BackgroundTasks):
    """Trigger the full outlook generation"""
    try:
        # Run the existing powerful script in background
        script_path = "/home/workdir/artifacts/run_horizon_outlook.py"
        
        # For demo, we run it (in production you'd call the full agent logic)
        result = subprocess.run(
            ["python3", script_path],
            capture_output=True,
            text=True,
            timeout=120
        )
        
        # Find the latest PDF
        pdf_files = list(OUTPUT_DIR.glob("Strategic_Horizon_Outlook_*.pdf"))
        latest_pdf = max(pdf_files, key=os.path.getctime) if pdf_files else None
        
        charts = list(OUTPUT_DIR.glob("horizon_outlook_*.png"))
        
        return JSONResponse({
            "status": "success",
            "message": "Outlook generated successfully",
            "pdf_url": f"/download/{latest_pdf.name}" if latest_pdf else None,
            "charts": [f"/download/{c.name}" for c in charts[-3:]] if charts else [],
            "stdout": result.stdout[-500:] if result.stdout else "",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        }, status_code=500)

@app.get("/download/{filename}")
async def download_file(filename: str):
    file_path = OUTPUT_DIR / filename
    if file_path.exists():
        return FileResponse(file_path, filename=filename)
    return JSONResponse({"error": "File not found"}, status_code=404)

@app.get("/grok-prompt")
async def get_grok_prompt():
    """Returns the ready-to-paste v4.0 prompt + user message"""
    prompt = """[Paste the full v4.0 system prompt here from the .md file]

Run the Strategic Horizon Outlook for Kristofer’s portfolio $ONDS $DPRO $PRME $RXRX as of today."""
    
    return JSONResponse({
        "prompt": prompt,
        "user_message": "Run the full Strategic Horizon Outlook for Kristofer’s portfolio $ONDS $DPRO $PRME $RXRX using the latest data and all agents."
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)