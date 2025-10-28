# backend/pdf_reportlab.py
from .renderers import get_renderer

def build_pdf(cv):
    renderer = get_renderer(getattr(cv, "design", "classic"))
    return renderer(cv)