"""Generate laporan PDF untuk tugas Flask Routing."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)

BASE = Path(__file__).resolve().parent
OUT = BASE / "FlaskRouting_Naufal_154.pdf"
REPO = "https://github.com/coannanaufal-debug/FlaskRouting_154"

styles = getSampleStyleSheet()
h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontSize=18, spaceAfter=8, alignment=TA_CENTER
)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=13, spaceBefore=10, spaceAfter=6)
body = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=10, leading=14)
small = ParagraphStyle("Small", parent=body, fontSize=9, textColor=colors.HexColor("#555555"))
code = ParagraphStyle(
    "Code", parent=styles["Code"], fontName="Courier", fontSize=8, leading=10.5,
    backColor=colors.HexColor("#F3F4F6"), borderPadding=6, leftIndent=2,
)


def code_block(path: Path) -> Preformatted:
    text = path.read_text(encoding="utf-8").rstrip()
    return Preformatted(text, code)


def screenshot(name: str, caption: str, width=165 * mm):
    path = BASE / "screenshots" / name
    from PIL import Image as PILImage

    with PILImage.open(path) as im:
        w, h = im.size
    height = width * h / w
    return [
        Image(str(path), width=width, height=height),
        Paragraph(caption, small),
        Spacer(1, 8),
    ]


story = []
story.append(Paragraph("Flask Routing &mdash; Web Form dengan Flask", h1))
story.append(Paragraph("Tugas Pertemuan 13", small))
story.append(Spacer(1, 10))

story.append(Paragraph("Identitas Diri", h2))
story.append(Paragraph("<b>Nama</b>: COANNA NAUFAL RABBANI", body))
story.append(Paragraph("<b>NIM</b>: 20250140154", body))
story.append(Paragraph("<b>Topik</b>: Web Form dengan Flask &mdash; memakai file HTML di dalam route Flask", body))
story.append(Paragraph(f"<b>Repository</b>: {REPO}", body))
story.append(Spacer(1, 8))

story.append(Paragraph("Permasalahan dan Perbaikan", h2))
story.append(
    Paragraph(
        "Kode awal hanya memiliki route <font face='Courier'>/success/&lt;name&gt;</font> dan "
        "<font face='Courier'>/login</font>. File <font face='Courier'>html.html</font> berdiri "
        "sendiri (form statis dengan action absolut), jadi tidak pernah dipakai aplikasi Flask. "
        "Selain itu, saat GET <font face='Courier'>/login</font> tanpa parameter, kode melakukan "
        "redirect ke <font face='Courier'>/success/None</font>.",
        body,
    )
)
story.append(
    Paragraph(
        "Perbaikan: form dipindah ke folder <font face='Courier'>templates/</font> dan dirender "
        "lewat <font face='Courier'>render_template()</font>. Route <font face='Courier'>/</font> "
        "menampilkan form, <font face='Courier'>/login</font> memproses POST/GET, dan GET tanpa "
        "nama menampilkan kembali form dengan pesan validasi. Action form memakai "
        "<font face='Courier'>{{ url_for('login') }}</font>. Tampilan dibuat sebagai card login "
        "sederhana dengan CSS di folder <font face='Courier'>static/</font> yang dimuat lewat "
        "<font face='Courier'>url_for('static', filename='style.css')</font>.",
        body,
    )
)

story.append(Paragraph("Kode Lengkap &mdash; pp.py", h2))
story.append(code_block(BASE / "pp.py"))
story.append(Spacer(1, 10))

story.append(Paragraph("Kode Lengkap &mdash; templates/html.html", h2))
story.append(code_block(BASE / "templates" / "html.html"))
story.append(Spacer(1, 10))

story.append(Paragraph("Kode Lengkap &mdash; static/style.css", h2))
story.append(code_block(BASE / "static" / "style.css"))

story.append(PageBreak())
story.append(Paragraph("Hasil Eksekusi Project", h2))
story.append(
    Paragraph(
        "Aplikasi dijalankan dengan <font face='Courier'>python pp.py</font> lalu dibuka di "
        "<font face='Courier'>http://127.0.0.1:5000/</font>.",
        body,
    )
)
story.append(Spacer(1, 6))
story.extend(screenshot("01_form_login.png", "Gambar 1. Halaman form login yang dirender Flask dari templates/html.html."))
story.extend(screenshot("02_success_welcome.png", "Gambar 2. Hasil setelah form di-submit: redirect ke /success/Naufal."))
story.extend(screenshot("03_get_login_validation.png", "Gambar 3. GET /login tanpa parameter kini menampilkan form + pesan validasi (bukan /success/None)."))

story.append(Paragraph("Repository GitHub", h2))
story.append(Paragraph(f"Nama repository: <b>FlaskRouting_154</b>", body))
story.append(Paragraph(f"URL: {REPO}", body))
story.append(
    Paragraph(
        "Struktur: <font face='Courier'>pp.py</font>, "
        "<font face='Courier'>templates/html.html</font>, "
        "<font face='Courier'>requirements.txt</font>, "
        "<font face='Courier'>static/style.css</font>, "
        "<font face='Courier'>README.md</font>, dan folder screenshots.",
        body,
    )
)

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
    title="FlaskRouting_Naufal_154", author="COANNA NAUFAL RABBANI",
)
doc.build(story)
print(f"PDF dibuat: {OUT}")
