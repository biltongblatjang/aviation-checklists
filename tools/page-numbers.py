#!/usr/bin/env python3
"""Stamp "Page n of N" at the bottom centre of each 4col checklist PDF.

The compiler leaves a 20 pt bottom margin; the number sits inside it, so it
never overlaps the checklist. Usage: page-numbers.py FILE.4col.pdf [...]
"""
import io
import sys

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas


def stamp(path):
    reader = PdfReader(path)
    total = len(reader.pages)
    writer = PdfWriter()
    for n, page in enumerate(reader.pages, start=1):
        w = float(page.mediabox.width)
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(w, float(page.mediabox.height)))
        c.setFont('Helvetica', 7)
        c.setFillGray(0.35)
        c.drawCentredString(w / 2, 8, f'Page {n} of {total}')
        c.save()
        buf.seek(0)
        page.merge_page(PdfReader(buf).pages[0])
        writer.add_page(page)
    if reader.metadata:
        writer.add_metadata(dict(reader.metadata))
    with open(path, 'wb') as f:
        writer.write(f)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        stamp(p)
        print('numbered', p)
