"""Make a locked Speak! Student's Book fillable, then lock it again.

Adds a text field on every gap and writing line, a checkbox on every ☐, and a
multiline field in each "My notes" box. The new lock allows print, fill forms
and notes only (no copy, no edit). Student's Books only: the Teacher's Guide
stays as `speak_tools.py lock` leaves it.

Usage: python3 make_fillable.py IN.pdf [OUT.pdf]   (no OUT = replace IN)
Needs: pip install pymupdf pypdf cryptography
"""
import os, sys, secrets, tempfile
import pymupdf as fitz
from pypdf import PdfReader, PdfWriter

INK = (0.06, 0.29, 0.35)                               # Speak dark petrol
GAP_FILLS = {(0.49, 0.52, 0.54), (0.55, 0.58, 0.6)}    # gap / writing-line underline colours
NOTES_LABELS = {"NOTES", "APPUNTI", "NOTAS", "NOTIZEN"}  # last word of the My notes label


def text_field(page, rect, name, multiline=False):
    w = fitz.Widget()
    w.field_type = fitz.PDF_WIDGET_TYPE_TEXT
    w.field_name, w.rect = name, rect
    w.text_font, w.text_fontsize, w.text_color = "Helv", (11 if multiline else 10), INK
    w.border_width, w.fill_color = 0, None
    if multiline:
        w.field_flags |= fitz.PDF_TX_FIELD_IS_MULTILINE
    page.add_widget(w)


def check_box(page, rect, name):
    w = fitz.Widget()
    w.field_type = fitz.PDF_WIDGET_TYPE_CHECKBOX
    w.field_name, w.rect = name, rect
    w.border_width, w.fill_color, w.text_color = 0, None, INK
    page.add_widget(w)


def add_fields(doc):
    n = {"gap": 0, "box": 0, "notes": 0}
    for pno, page in enumerate(doc, 1):
        words = page.get_text("words")
        # gaps and writing lines: shapes whose bottom border has the gap colour
        seen = []
        for dr in page.get_drawings():
            f, r = dr.get("fill"), dr["rect"]
            if dr["type"] != "f" or not f or tuple(round(x, 2) for x in f) not in GAP_FILLS:
                continue
            if r.width < 18 or r.height > 40:
                continue
            if r.height < 6:                       # bare line: the field sits just above it
                r = fitz.Rect(r.x0, r.y1 - 15, r.x1, r.y1)
            if any(abs(r.y1 - s.y1) < 2 and abs(r.x0 - s.x0) < 2 for s in seen):
                continue
            seen.append(r)
            n["gap"] += 1
            text_field(page, fitz.Rect(r.x0 + 1, r.y0, r.x1 - 1, r.y1 - 0.5), f"p{pno}_gap{n['gap']}")
        # blanks typed as underscores, e.g. "___ / 8"
        for wd in words:
            if set(wd[4].strip(".,:;")) == {"_"} and wd[2] - wd[0] > 12:
                n["gap"] += 1
                text_field(page, fitz.Rect(wd[0], wd[1] - 2, wd[2], wd[3]), f"p{pno}_gap{n['gap']}")
        # tick boxes drawn as the ☐ glyph
        for wd in words:
            if wd[4] == "☐":
                n["box"] += 1
                check_box(page, fitz.Rect(wd[:4]), f"p{pno}_box{n['box']}")
        # My notes box: one multiline field from the label down to the box bottom
        lab = [wd for wd in words if wd[4] in NOTES_LABELS and wd[1] > page.rect.height / 2]
        foot = [wd for wd in words if wd[4] == "©"]
        if lab and foot:
            x0 = min(wd[0] for wd in words if abs(wd[1] - lab[-1][1]) < 2) - 6
            n["notes"] += 1
            text_field(page, fitz.Rect(x0 + 4, lab[-1][3] + 3, page.rect.width - x0 - 4, foot[0][1] - 14),
                       f"p{pno}_notes", multiline=True)
    return n


def main(src, out=None):
    out = out or src
    r = PdfReader(src)
    if r.is_encrypted:
        r.decrypt("")
    fd, tmp = tempfile.mkstemp(suffix=".pdf"); os.close(fd)
    PdfWriter(clone_from=r).write(tmp)
    doc = fitz.open(tmp)
    if doc.is_form_pdf:
        sys.exit(f"{src}: already fillable, nothing done")
    n = add_fields(doc)
    perms = fitz.PDF_PERM_PRINT | fitz.PDF_PERM_PRINT_HQ | fitz.PDF_PERM_FORM | fitz.PDF_PERM_ANNOTATE
    fd, tmp2 = tempfile.mkstemp(suffix=".pdf"); os.close(fd)
    doc.save(tmp2, encryption=fitz.PDF_ENCRYPT_AES_256, owner_pw=secrets.token_hex(16), user_pw="",
             permissions=perms, garbage=3, deflate=True)
    doc.close(); os.remove(tmp)
    os.replace(tmp2, out)
    print(f"{os.path.basename(out)}: {n['gap']} gaps, {n['box']} boxes, {n['notes']} notes boxes")


if __name__ == "__main__":
    main(*sys.argv[1:3])
