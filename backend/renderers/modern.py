# backend/renderers/modern.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import mm
from typing import Optional

NAME = "modern"

def render(cv) -> bytes:
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=16*mm, rightMargin=16*mm,
        topMargin=16*mm, bottomMargin=16*mm,
        title=(cv.personal.name or '').strip(),
    )

    styles = getSampleStyleSheet()
    # leicht andere Typo/Abstände, damit man den Unterschied sieht
    styles.add(ParagraphStyle(name="H1", parent=styles["Heading1"], fontSize=17, leading=21, spaceAfter=4))
    styles.add(ParagraphStyle(name="H2", parent=styles["Heading2"], fontSize=12, leading=16, spaceBefore=6, spaceAfter=3))
    styles.add(ParagraphStyle(name="Body", parent=styles["Normal"], fontSize=10.5, leading=14))
    styles.add(ParagraphStyle(name="Muted", parent=styles["Normal"], fontSize=9.5, textColor=colors.HexColor("#6B7280")))

    flow = []

    # Kopf
    name  = cv.personal.name or "Vorname Nachname"
    title = cv.personal.title or "Position/Titel"
    flow.append(Paragraph(f"<b>{name}</b>", styles["H1"]))
    flow.append(Paragraph(title, styles["Muted"]))
    flow.append(Spacer(1, 6))

    # dünne Linie
    line = Table([[""]], colWidths=[170*mm], rowHeights=[0.5])
    line.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#E5E7EB"))]))
    flow.append(line)
    flow.append(Spacer(1, 8))

    # „modern“: Inhalte schlicht untereinander (du kannst später zu Grid 1/2 aufteilen)
    # Kontakt
    flow.append(Paragraph("Kontakt", styles["H2"]))
    parts = []
    if cv.personal.email:    parts.append(cv.personal.email)
    if cv.personal.phone:    parts.append(cv.personal.phone)
    if cv.personal.location: parts.append(cv.personal.location)
    flow.append(Paragraph(" · ".join(parts) if parts else "—", styles["Body"]))
    flow.append(Spacer(1, 6))

    # Skills
    if cv.skills:
        flow.append(Paragraph("Skills", styles["H2"]))
        flow.append(Paragraph(", ".join(s or "Skill" for s in cv.skills), styles["Body"]))
        flow.append(Spacer(1, 6))

    # Summary
    if cv.summary:
        flow.append(Paragraph("Profil", styles["H2"]))
        flow.append(Paragraph(cv.summary, styles["Body"]))
        flow.append(Spacer(1, 6))

    # Experience
    if cv.experience:
        flow.append(Paragraph("Berufserfahrung", styles["H2"]))
        for e in cv.experience:
            role    = e.role or "Rolle"
            company = e.company or "Firma"
            period  = f"{e.start or ''} – {e.end or ''}".strip(" –")
            flow.append(Paragraph(f"<b>{role}</b> · {company}", styles["Body"]))
            if period:
                flow.append(Paragraph(period, styles["Muted"]))
            if e.desc:
                flow.append(Paragraph(e.desc, styles["Body"]))
            flow.append(Spacer(1, 4))

    # Education
    if cv.education:
        flow.append(Paragraph("Ausbildung", styles["H2"]))
        for ed in cv.education:
            degree = ed.degree or "Abschluss"
            school = ed.school or "Schule/Uni"
            year   = ed.year   or "Jahr"
            flow.append(Paragraph(f"<b>{degree}</b>", styles["Body"]))
            flow.append(Paragraph(f"{school} · {year}", styles["Muted"]))
            flow.append(Spacer(1, 4))

    doc.build(flow)
    pdf = buf.getvalue()
    buf.close()
    return pdf