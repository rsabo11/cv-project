from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from io import BytesIO

from .models import CV
from .pdf_reportlab import build_pdf

app = FastAPI(title="CV-PDF API (ReportLab)")

# CORS offen für lokal – bei Deployment bitte einschränken
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_headers=["*"],
    allow_methods=["*"],
)

@app.post("/generate", response_class=StreamingResponse)
def generate(cv: CV):
    pdf = build_pdf(cv)
    return StreamingResponse(
        BytesIO(pdf),
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="cv.pdf"'},
    )