# backend/renderers/minimal.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

NAME = "minimal"

def render(cv) -> bytes:
    """
    Minimal-Design:
    - viel Weißraum
    - dünne Linien
    - serifenlose, kleine Typo
    - klare Sektionstitel in Grau
    - keine Tags / Pillen, alles sehr reduziert
    """
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=22*mm, rightMargin=22*mm,
        topMargin=20*mm, bottomMargin=22*mm,
        title=(cv.personal.name or "").strip(),
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Name",  parent=styles["Normal"], fontSize=16, leading=20))
    styles.add(ParagraphStyle(name="Role",  parent=styles["Normal"], fontSize=10.5, leading=14, textColor=colors.HexColor("#6B7280")))
    styles.add(ParagraphStyle(name="H",     parent=styles["Normal"], fontSize=9.5, leading=13, textColor=colors.HexColor("#6B7280"), spaceBefore=10, spaceAfter=4))
    styles.add(ParagraphStyle(name="Body",  parent=styles["Normal"], fontSize=10.5, leading=14))
    styles.add(ParagraphStyle(name="Muted", parent=styles["Normal"], fontSize=9.5,  leading=13, textColor=colors.HexColor("#6B7280")))

    flow = []

    # Kopf: nur Name + Rolle, ohne Foto, sehr reduziert
    name  = cv.personal.name or "Vorname Nachname"
    title = cv.personal.title or "Position/Titel"
    flow.append(Paragraph(name, styles["Name"]))
    if title:
        flow.append(Paragraph(title, styles["Role"]))
    flow.append(Spacer(1, 8))

    # Dünne Linie
    line = Table([[""]], colWidths=[(A4[0] - (22*mm + 22*mm))], rowHeights=[0.4])
    line.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#E5E7EB"))]))
    flow.append(line)
    flow.append(Spacer(1, 6))

    # Kontakt (eine Zeile, sehr schlicht)
    parts = []
    if cv.personal.email:    parts.append(cv.personal.email)
    if cv.personal.phone:    parts.append(cv.personal.phone)
    if cv.personal.location: parts.append(cv.personal.location)
    if parts:
        flow.append(Paragraph(" / ".join(parts), styles["Muted"]))
        flow.append(Spacer(1, 6))

    # Summary
    if cv.summary:
        flow.append(Paragraph("Profil", styles["H"]))
        flow.append(Paragraph(cv.summary, styles["Body"]))

    # Experience
    if cv.experience:
        flow.append(Paragraph("Berufserfahrung", styles["H"]))
        for e in cv.experience:
            role    = e.role or "Rolle"
            company = e.company or "Firma"
            period  = f"{e.start or ''} – {e.end or ''}".strip(" –")
            flow.append(Paragraph(f"<b>{role}</b> · {company}", styles["Body"]))
            if period:
                flow.append(Paragraph(period, styles["Muted"]))
            if e.desc:
                flow.append(Paragraph(e.desc, styles["Body"]))
            flow.append(Spacer(1, 3))

    # Education
    if cv.education:
        flow.append(Paragraph("Ausbildung", styles["H"]))
        for ed in cv.education:
            degree = ed.degree or "Abschluss"
            school = ed.school or "Schule/Uni"
            year   = ed.year   or "Jahr"
            flow.append(Paragraph(f"<b>{degree}</b>", styles["Body"]))
            flow.append(Paragraph(f"{school} · {year}", styles["Muted"]))
            flow.append(Spacer(1, 3))

    doc.build(flow)
    pdf = buf.getvalue()
    buf.close()
    return pdf