from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import mm
from PIL import Image
import base64
import re
from typing import Optional

# --- Helpers -----------------------------------------------------------------

def _maybe_decode_data_uri(data_uri: Optional[str]) -> Optional[bytes]:
    """
    Erwartet data:image/...;base64,AAAA... und gibt Bytes zurück.
    Für Remote-URLs könntest du später requests.get(...) ergänzen.
    """
    if not data_uri:
        return None
    m = re.match(r"^data:.+;base64,(.+)$", data_uri)
    if not m:
        return None
    return base64.b64decode(m.group(1))

# --- PDF Builder --------------------------------------------------------------

def build_pdf(cv) -> bytes:
    buf = BytesIO()

    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=20*mm,
        rightMargin=20*mm,
        topMargin=18*mm,
        bottomMargin=20*mm,
        title=f"CV {cv.personal.name or ''}".strip(),
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="H1",
        parent=styles["Heading1"],
        fontSize=18,
        leading=22,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        name="H2",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        spaceBefore=8,
        spaceAfter=4,
        textColor=colors.HexColor("#111827"),
    ))
    styles.add(ParagraphStyle(
        name="Body",
        parent=styles["Normal"],
        fontSize=10.5,
        leading=14,
    ))
    styles.add(ParagraphStyle(
        name="Muted",
        parent=styles["Normal"],
        fontSize=9.5,
        textColor=colors.HexColor("#6B7280"),
    ))
    styles.add(ParagraphStyle(
        name="Tag",
        parent=styles["Normal"],
        fontSize=9.5,
        backColor=colors.HexColor("#F3F4F6"),
        borderColor=colors.HexColor("#D1D5DB"),
        borderWidth=0.25,
        borderPadding=(2,2,2,2),
    ))

    flow = []

    # Kopf: Name + Titel evtl. Foto
    name = cv.personal.name or "Vorname Nachname"
    title = cv.personal.title or "Position/Titel"

    # Kopfzeile als Tabelle (Name links, optional Foto rechts)
    photo_bytes = _maybe_decode_data_uri(cv.personal.photo)
    head_cells = [[
        Paragraph(f"<b>{name}</b>", styles["H1"]),
        ""
    ]]
    if photo_bytes:
        # Foto temporär skalieren (klein), ohne separate Datei
        img = Image.open(BytesIO(photo_bytes))
        # Zielbreite ~ 28mm
        max_w = 28 * mm
        ratio = max_w / img.width
        target = img.resize((int(img.width*ratio), int(img.height*ratio)))
        bio = BytesIO()
        target.save(bio, format="PNG")
        head_cells[0][1] = bio.getvalue()  # raw bytes -> ReportLab kann Bilddaten in Tabellen

    head = Table(head_cells, colWidths=[None, 32*mm])
    head.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 0),
        ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING", (0,0), (-1,-1), 0),
        ("BOTTOMPADDING", (0,0), (-1,-1), 0),
    ]))
    flow.append(head)
    flow.append(Paragraph(title, styles["Muted"]))
    flow.append(Spacer(1, 6))

    # Trennlinie
    line = Table([[""]], colWidths=[170*mm], rowHeights=[0.6])
    line.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#E5E7EB"))]))
    flow.append(line)
    flow.append(Spacer(1, 8))

    # Sidebar (Kontakt/Skills) + Main (Summary, Experience, Education)
    # Fürs MVP einfach in Reihenfolge untereinander:

    # Kontakt
    flow.append(Paragraph("Kontakt", styles["H2"]))
    contact_parts = []
    if cv.personal.email:    contact_parts.append(cv.personal.email)
    if cv.personal.phone:    contact_parts.append(cv.personal.phone)
    if cv.personal.location: contact_parts.append(cv.personal.location)
    if not contact_parts:    contact_parts = ["—"]
    flow.append(Paragraph(" · ".join(contact_parts), styles["Body"]))
    flow.append(Spacer(1, 6))

    # Skills
    if cv.skills:
        flow.append(Paragraph("Skills", styles["H2"]))
        # in Zeilen umbrechen
        tags = " ".join([f'<font backColor="#F3F4F6">{s or "Skill"}</font>' for s in cv.skills])
        flow.append(Paragraph(tags, styles["Body"]))
        flow.append(Spacer(1, 6))

    # Summary
    if cv.summary:
        flow.append(Paragraph("Profil", styles["H2"]))
        flow.append(Paragraph(cv.summary, styles["Body"]))
        flow.append(Spacer(1, 6))

    # Berufserfahrung
    if cv.experience:
        flow.append(Paragraph("Berufserfahrung", styles["H2"]))
        for e in cv.experience:
            role = e.role or "Rolle"
            company = e.company or "Firma"
            period = f"{e.start or ''} – {e.end or ''}".strip(" –")
            flow.append(Paragraph(f"<b>{role}</b> · {company}", styles["Body"]))
            if period:
                flow.append(Paragraph(period, styles["Muted"]))
            if e.desc:
                flow.append(Paragraph(e.desc, styles["Body"]))
            flow.append(Spacer(1, 4))

    # Ausbildung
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
    pdf_bytes = buf.getvalue()
    buf.close()
    return pdf_bytes