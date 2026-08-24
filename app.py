import os
import io
import json
import logging
from typing import Optional
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from resume_generator import generate_resume_json, validate_resume_input
from template_engine import render_portfolio_html

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ResumeApp")

app = FastAPI(title="GetUHired – AI Resume Portfolio Generator", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure static/template directories exist
os.makedirs("static/css", exist_ok=True)
os.makedirs("static/js", exist_ok=True)
os.makedirs("templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")


class ResumeRequest(BaseModel):
    resume_text: str
    template_style: Optional[str] = "modern"


@app.get("/", response_class=HTMLResponse)
async def get_index():
    """Serve the main frontend UI."""
    index_path = os.path.join("templates", "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>GetUHired — AI Resume Portfolio Generator — place templates/index.html to begin.</h1>"


@app.post("/api/generate-resume")
async def generate_resume_endpoint(payload: ResumeRequest):
    """
    Accept resume text, run it through the Gemini parser (or fallback),
    and return structured JSON plus a rendered HTML portfolio string.
    """
    try:
        is_valid, msg = validate_resume_input(payload.resume_text)
        if not is_valid:
            raise HTTPException(status_code=400, detail=msg)

        data = generate_resume_json(payload.resume_text)
        html_portfolio = render_portfolio_html(data, template_type=payload.template_style or "modern")

        return JSONResponse(content={
            "status": "success",
            "data": data,
            "html": html_portfolio
        })
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Generate resume error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/upload-resume")
async def upload_resume_file(file: UploadFile = File(...)):
    """
    Accept a .txt or .docx resume file upload, extract text,
    parse it, and return structured data + rendered HTML.
    """
    try:
        content_bytes = await file.read()
        filename = file.filename.lower()
        resume_text = ""

        if filename.endswith(".txt"):
            resume_text = content_bytes.decode("utf-8", errors="ignore")
        elif filename.endswith(".docx"):
            import docx
            doc = docx.Document(io.BytesIO(content_bytes))
            resume_text = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        else:
            # Attempt plain-text decode for any other file type
            resume_text = content_bytes.decode("utf-8", errors="ignore")

        is_valid, msg = validate_resume_input(resume_text)
        if not is_valid:
            raise HTTPException(status_code=400, detail=msg)

        data = generate_resume_json(resume_text)
        html_portfolio = render_portfolio_html(data)

        return JSONResponse(content={
            "status": "success",
            "extracted_text": resume_text,
            "data": data,
            "html": html_portfolio
        })
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process uploaded file: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
