#!/usr/bin/env python3
"""Regenerate specs/*.pdf specification sheets (corrected caliber, 2026-12-17).

Layout mirrors the previous sheets: header, title, intro, electrical table,
available ratings + protection/commercial terms, footer.
Run: PYTHONPATH=~/workspace/tools/pylibs python3 gen_specs.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas

INK = HexColor("#0a1a2e")
BLUE = HexColor("#0057b8")
GREY = HexColor("#475569")
LIGHT = HexColor("#e2e8f0")

COMMON_PROTECTION = [
    "Over-voltage, over-current, over-temperature and",
    "short-circuit protection",
    "",
    "CE and RoHS standard on every model",
    "",
    "UL available per model (4-6 weeks from order",
    "confirmation)",
    "",
    "BIS certified for India",
    "",
    "Routine 2-hour aging test before packing",
]
COMMON_TERMS = [
    "MOQ: 50 pcs per stock model; 500 pcs for custom OEM",
    "Lead time: 3-7 days stock; 25-30 days OEM; 5 days",
    "samples",
    "Payment: 30% T/T deposit, 70% before shipment",
    "Warranty: see table above; excludes lightning, water",
    "ingress and miswiring",
]

SHEETS = [
    dict(
        file="chugao-indoor-led-drivers-6-1000w.pdf",
        title="Indoor LED Drivers (6-1000W)",
        intro="Indoor LED drivers for ceiling lights, panel lights, troffers and linear fixtures.",
        intro2="Fan-less silent operation, non-PFC design.",
        url="https://www.chugaopower.com/products/indoor/",
        rows=[
            ("Power range", "6W - 1000W"),
            ("Ingress protection", "IP20"),
            ("Input voltage", "AC 190-264V"),
            ("Output voltage", "DC 5 / 12 / 24 / 36 / 48V"),
            ("Efficiency", "\u226588%"),
            ("Power factor", "Non-PFC design"),
            ("Ripple and noise", "\u2264100mV"),
            ("Surge protection", "4kV"),
            ("Operating temperature", "-30\u00b0C to +60\u00b0C"),
            ("MTBF", "100,000 hours"),
            ("Warranty", "3 years"),
            ("Key features", "Fan-less silent operation, non-PFC design"),
        ],
        ratings=[("50W", "12V / 24V"), ("75W", "12V / 24V"), ("100W", "12V / 24V"),
                 ("150W", "12V / 24V"), ("200W", "12V / 24V"), ("300W", "12V / 24V"),
                 ("400W", "12V / 24V")],
    ),
    dict(
        file="chugao-ip43-rainproof-led-drivers-100-600w.pdf",
        title="IP43 Rainproof LED Drivers (100-600W)",
        intro="Metal-case IP43 rainproof drivers for signage, billboards, channel letters and covered",
        intro2="semi-outdoor installations.",
        url="https://www.chugaopower.com/products/ip43/",
        rows=[
            ("Power range", "100W - 600W"),
            ("Ingress protection", "IP43 (metal case)"),
            ("Input voltage", "AC 190-264V"),
            ("Output voltage", "DC 5 / 12 / 24 / 36 / 48V"),
            ("Efficiency", "\u226588%"),
            ("Power factor", "Non-PFC design"),
            ("Ripple and noise", "\u2264120mV"),
            ("Surge protection", "6kV"),
            ("Operating temperature", "-30\u00b0C to +60\u00b0C"),
            ("MTBF", "100,000 hours"),
            ("Warranty", "3 years"),
            ("Key features", "Metal case with mesh vents, corrosion resistant"),
        ],
        ratings=[("100W", "12V / 24V"), ("150W", "12V / 24V"), ("200W", "12V / 24V"),
                 ("300W", "12V / 24V"), ("400W", "12V / 24V"), ("500W", "12V / 24V"),
                 ("600W", "12V / 24V")],
    ),
    dict(
        file="chugao-ip67-waterproof-led-drivers-10-400w.pdf",
        title="IP67 Waterproof LED Drivers (10-400W)",
        intro="Fully potted IP67 waterproof drivers for outdoor LED strips, landscape lighting,",
        intro2="fountains, pools and marine installs.",
        url="https://www.chugaopower.com/products/ip67/",
        rows=[
            ("Power range", "10W - 400W"),
            ("Ingress protection", "IP67 (potting)"),
            ("Input voltage", "AC 90-305V"),
            ("Output voltage", "DC 5 / 12 / 24 / 36 / 48V"),
            ("Efficiency", "\u226587%"),
            ("Power factor", "Non-PFC design"),
            ("Ripple and noise", "\u2264100mV"),
            ("Surge protection", "6kV"),
            ("Operating temperature", "-30\u00b0C to +60\u00b0C"),
            ("MTBF", "80,000 hours"),
            ("Warranty", "3 years"),
            ("Key features", "Fully sealed silicone potting, salt-spray tested"),
        ],
        ratings=[("10W", "12V / 24V"), ("20W", "12V / 24V"), ("30W", "12V / 24V"),
                 ("60W", "12V / 24V"), ("100W", "12V / 24V"), ("150W", "12V / 24V"),
                 ("200W", "12V / 24V"), ("300W", "12V / 24V"), ("400W", "12V / 24V")],
    ),
    dict(
        file="chugao-led-adapters-5-200w.pdf",
        title="LED Adapters (5-200W)",
        intro="Compact AC/DC adapters for LED strips, LED modules, edge-lit signs and small fixtures.",
        intro2="Universal 100-240V input, 3-year warranty.",
        url="https://www.chugaopower.com/products/adapters/",
        rows=[
            ("Power range", "5W - 200W"),
            ("Ingress protection", "IP20 (indoor)"),
            ("Input voltage", "AC 100-240V universal"),
            ("Output voltage", "DC 5 / 12 / 24 / 36 / 48V"),
            ("Efficiency", "\u226583%"),
            ("Ripple and noise", "\u2264120mV"),
            ("Surge protection", "4kV"),
            ("Operating temperature", "-20\u00b0C to +50\u00b0C"),
            ("MTBF", "50,000 hours"),
            ("Warranty", "3 years"),
            ("Key features", "Wall-mount and desktop, universal input, four protections"),
        ],
        ratings=[("5W", "12V"), ("12W", "12V / 24V"), ("24W", "12V / 24V"),
                 ("36W", "12V / 24V / 36V"), ("60W", "12V / 24V"),
                 ("100W", "12V / 24V / 36V / 48V"), ("150W", "12V / 24V / 36V / 48V"),
                 ("200W", "12V / 24V / 36V / 48V")],
    ),
]


def draw(sheet, outdir="specs"):
    path = os.path.join(outdir, sheet["file"])
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle(f"CHUGAO {sheet['title']} - Specification Sheet")
    c.setAuthor("Zhongshan Chugao Electronic Technology Co., Ltd.")
    w, h = A4
    x = 18 * mm
    y = h - 18 * mm
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(x, y, "CHUGAO Power")
    y -= 7 * mm
    c.setFillColor(GREY)
    c.setFont("Helvetica", 8.5)
    c.drawString(x, y, "ZHONGSHAN CHUGAO ELECTRONIC TECHNOLOGY CO., LTD. \u00b7 LED SWITCHING POWER SUPPLIES SINCE 2008")
    y -= 4 * mm
    c.setStrokeColor(BLUE)
    c.setLineWidth(1.2)
    c.line(x, y, w - x, y)
    y -= 12 * mm
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 17)
    c.drawString(x, y, sheet["title"])
    y -= 7 * mm
    c.setFont("Helvetica", 10.5)
    c.drawString(x, y, sheet["intro"])
    y -= 5.5 * mm
    c.drawString(x, y, sheet["intro2"])
    y -= 11 * mm
    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(BLUE)
    c.drawString(x, y, "ELECTRICAL & ENVIRONMENTAL")
    y -= 3 * mm
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.6)
    c.line(x, y, w - x, y)
    for label, value in sheet["rows"]:
        y -= 7.2 * mm
        c.setFillColor(GREY)
        c.setFont("Helvetica", 10.5)
        c.drawString(x + 2 * mm, y, label)
        c.setFillColor(INK)
        c.drawString(x + 62 * mm, y, value)
    y -= 12 * mm
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x, y, "AVAILABLE POWER RATINGS")
    side_x = x + 92 * mm
    c.drawString(side_x, y, "PROTECTION & COMPLIANCE")
    y -= 3 * mm
    c.setStrokeColor(LIGHT)
    c.line(x, y, w - x, y)
    top = y
    ry = top
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(GREY)
    ry -= 7 * mm
    c.drawString(x + 2 * mm, ry, "Power")
    c.drawString(x + 32 * mm, ry, "Output")
    c.setFont("Helvetica", 10.5)
    c.setFillColor(INK)
    for power, output in sheet["ratings"]:
        ry -= 7.2 * mm
        c.drawString(x + 2 * mm, ry, power)
        c.drawString(x + 32 * mm, ry, output)
    sy = top
    c.setFont("Helvetica", 9.5)
    for line in COMMON_PROTECTION:
        sy -= 5.6 * mm
        if line:
            c.drawString(side_x, sy, line)
    sy -= 8 * mm
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(side_x, sy, "COMMERCIAL TERMS")
    c.setFillColor(INK)
    c.setFont("Helvetica", 9.5)
    for line in COMMON_TERMS:
        sy -= 5.6 * mm
        c.drawString(side_x, sy, line)
    # footer
    fy = 20 * mm
    c.setStrokeColor(LIGHT)
    c.line(x, fy + 8 * mm, w - x, fy + 8 * mm)
    c.setFillColor(BLUE)
    c.setFont("Helvetica", 9.5)
    c.drawString(x, fy + 3 * mm, sheet["url"])
    c.setFillColor(GREY)
    c.setFont("Helvetica", 8)
    c.drawString(x, fy - 2 * mm,
                 "Specification sheet revision 2026-12. Values are typical at 25\u00b0C full load and may change without notice;")
    c.drawString(x, fy - 6 * mm, "request a certified datasheet for project submittals.")
    c.showPage()
    c.save()
    print("wrote", path)


if __name__ == "__main__":
    for s in SHEETS:
        draw(s)
