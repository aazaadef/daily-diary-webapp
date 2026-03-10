from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from .processing.engine import generate_daily_diary

app = FastAPI(title="Daily Diary Generator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Output directory for temporarily saving files
OUTPUT_DIR = "output_files"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Ensure static frontend directory is available
WEB_DIR = os.path.join(os.path.dirname(__file__), "web")
os.makedirs(WEB_DIR, exist_ok=True)

@app.post("/api/generate")
async def generate(
    detailed_file: UploadFile = File(...),
    metadata_file: UploadFile = File(...),
    country: str = Form(...),
    group: str = Form(...)
):
    # Validate files
    if not detailed_file.filename.endswith('.xlsx') or not metadata_file.filename.endswith('.xlsx'):
        raise HTTPException(status_code=400, detail="Only .xlsx files are allowed.")

    detailed_path = os.path.join(OUTPUT_DIR, detailed_file.filename)
    metadata_path = os.path.join(OUTPUT_DIR, metadata_file.filename)
    output_path = os.path.join(OUTPUT_DIR, "daily_diary.xlsx")

    # Save uploaded files temporarily
    try:
        with open(detailed_path, "wb") as buffer:
            shutil.copyfileobj(detailed_file.file, buffer)
        with open(metadata_path, "wb") as buffer:
            shutil.copyfileobj(metadata_file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save uploaded files: {str(e)}")

    # Process files
    try:
        generate_daily_diary(detailed_path, metadata_path, country, group, output_path)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")

    # Return result
    return FileResponse(
        path=output_path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="daily_diary.xlsx"
    )

@app.get("/")
def read_root():
    index_path = os.path.join(WEB_DIR, "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>Index.html not found, please create web/index.html</h1>", status_code=404)
