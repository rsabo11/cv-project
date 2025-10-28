# backend/renderers/modern_plus.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

NAME = "modern_plus"

ACCENT = colors.HexColor("#2563EB")   # Blau
MUTED  = colors.HexColor("#6B7280")   # Grau
HAIR   = colors.HexColor("#E5E7EB")   # feine Linie

def render(cv) -> bytes:
    """
    Modern Plus:
    - Zweispaltig: linke Sidebar (Kontakt/Skills), rechts Hauptinhalt
    - Akzentfarbe in Überschriften/Linie
    - Reduzierte, klare Typo
    """
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=16*mm, rightMargin=16*mm,
        topMargin=18*mm, bottomMargin=18*mm,
        title=(getattr(getattr(cv, "personal", None), "name", "") or "").strip(),
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Name",  parent=styles["Normal"], fontSize=18, leading=22))
    styles.add(ParagraphStyle(name="Role",  parent=styles["Normal"], fontSize=11, leading=15, textColor=MUTED))
    styles.add(ParagraphStyle(name="H",     parent=styles["Normal"], fontSize=10.5, leading=14,
                              textColor=ACCENT, spaceBefore=6, spaceAfter=3))
    styles.add(ParagraphStyle(name="Body",  parent=styles["Normal"], fontSize=10.5, leading=14))
    styles.add(ParagraphStyle(name="Muted", parent=styles["Normal"], fontSize=9.5,  leading=13, textColor=MUTED))

    flow = []

    # Kopf
    personal = getattr(cv, "personal", None)
    name  = getattr(personal, "name", "") or "Vorname Nachname"
    title = getattr(personal, "title", "") or "Position/Titel"

    flow.append(Paragraph(f"<b>{name}</b>", styles["Name"]))
    if title:
        flow.append(Paragraph(title, styles["Role"]))
    flow.append(Spacer(1, 6))

    # Akzentlinie
    available_w = A4[0] - (16*mm + 16*mm)
    line = Table([[""]], colWidths=[available_w], rowHeights=[1.0])
    line.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), ACCENT)]))
    flow.append(line)
    flow.append(Spacer(1, 10))

    # Spaltenbreiten
    sidebar_w = 58*mm
    gutter    = 6*mm
    main_w    = available_w - sidebar_w - gutter

    # --- SIDEBAR (links) ---
    side = []
    side.append(Paragraph("Kontakt", styles["H"]))
    contact_lines = []
    if getattr(personal, "email", None):    contact_lines.append(personal.email)
    if getattr(personal, "phone", None):    contact_lines.append(personal.phone)
    if getattr(personal, "location", None): contact_lines.append(personal.location)
    side.append(Paragraph("<br/>".join(contact_lines) if contact_lines else "—", styles["Muted"]))
    side.append(Spacer(1, 6))

    skills = getattr(cv, "skills", []) or []
    if skills:
        side.append(Paragraph("Skills", styles["H"]))
        side.append(Paragraph(", ".join(s or "Skill" for s in skills), styles["Body"]))
        side.append(Spacer(1, 6))

    # --- MAIN (rechts) ---
    main = []

    summary = getattr(cv, "summary", "")
    if summary:
        main.append(Paragraph("Profil", styles["H"]))
        main.append(Paragraph(summary, styles["Body"]))
        main.append(Spacer(1, 6))

    experience = getattr(cv, "experience", []) or []
    if experience:
        main.append(Paragraph("Berufserfahrung", styles["H"]))
        for e in experience:
            # e kann Dict oder Objekt sein
            role    = getattr(e, "role", None) or (e.get("role") if isinstance(e, dict) else None) or "Rolle"
            company = getattr(e, "company", None) or (e.get("company") if isinstance(e, dict) else None) or "Firma"
            start   = getattr(e, "start", None) or (e.get("start") if isinstance(e, dict) else None) or ""
            end     = getattr(e, "end", None)   or (e.get("end")   if isinstance(e, dict) else None) or ""
            desc    = getattr(e, "desc", None)  or (e.get("desc")  if isinstance(e, dict) else None) or ""

            period = f"{start} – {end}".strip(" –")
            main.append(Paragraph(f"<b>{role}</b> · {company}", styles["Body"]))
            if period:
                main.append(Paragraph(period, styles["Muted"]))
            if desc:
                main.append(Paragraph(desc, styles["Body"]))
            main.append(Spacer(1, 4))

    education = getattr(cv, "education", []) or []
    if education:
        main.append(Paragraph("Ausbildung", styles["H"]))
        for ed in education:
            degree = getattr(ed, "degree", None) or (ed.get("degree") if isinstance(ed, dict) else None) or "Abschluss"
            school = getattr(ed, "school", None) or (ed.get("school") if isinstance(ed, dict) else None) or "Schule/Uni"
            year   = getattr(ed, "year", None)   or (ed.get("year")   if isinstance(ed, dict) else None) or "Jahr"
            main.append(Paragraph(f"<b>{degree}</b>", styles["Body"]))
            main.append(Paragraph(f"{school} · {year}", styles["Muted"]))
            main.append(Spacer(1, 3))

    # Tabelle mit 2 Spalten: Sidebar | Main
    grid = Table(
        [[side, main]],
        colWidths=[sidebar_w, main_w],
        style=TableStyle([
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING",  (0,0), (-1,-1), 0),
            ("RIGHTPADDING", (0,0), (-1,-1), 0),
            ("TOPPADDING",   (0,0), (-1,-1), 0),
            ("BOTTOMPADDING",(0,0), (-1,-1), 0),
        ])
    )
    flow.append(grid)

    doc.build(flow)
    pdf = buf.getvalue()
    buf.close()
    return pdf