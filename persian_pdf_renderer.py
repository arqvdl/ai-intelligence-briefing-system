# -*- coding: utf-8 -*-
"""Renderer for Python-in-30-days daily PDFs. Doran font, RTL Persian, LTR code blocks."""
import arabic_reshaper, sys, os
from bidi.algorithm import get_display
from fpdf import FPDF

FDIR = "/home/hatch/workspace/user/files/"
FONTS = {
    ("doran", ""): "Doran-Regular_4_qbso.ttf",
    ("doran", "B"): "Doran-Bold_5_vqha.ttf",
    ("doran", "XB"): "Doran-ExtraBold_1_ckbq.ttf",
}

def fa(t):
    return get_display(arabic_reshaper.reshape(str(t)))

class PDF(FPDF):
    def __init__(self, course_title):
        super().__init__(orientation="P", unit="mm", format="A4")
        self.course_title = course_title
        for (fam, style), fn in FONTS.items():
            self.add_font(fam, style if style != "XB" else "B", FDIR + fn) if False else None
        self.add_font("doran", "", FDIR + "Doran-Regular_4_qbso.ttf")
        self.add_font("doran", "B", FDIR + "Doran-Bold_5_vqha.ttf")
        self.set_auto_page_break(True, margin=18)
        self.set_margins(16, 14, 16)
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("doran", "B", 9)
        self.set_text_color(110, 110, 110)
        self.cell(0, 7, fa(self.course_title), align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(200, 200, 200)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(3)
    def footer(self):
        self.set_y(-13)
        self.set_font("doran", "", 8)
        self.set_text_color(140, 140, 140)
        self.cell(0, 8, fa(f"صفحه {self.page_no()}"), align="C")

def build(blocks, out_path, course_title="پایتون در ۳۰ روز"):
    pdf = PDF(course_title)
    def R(t, size=11, bold=False, color=(30,30,30), align="R", lh=6.6, fill=None):
        pdf.set_x(pdf.l_margin)
        pdf.set_font("doran", "B" if bold else "", size)
        pdf.set_text_color(*color)
        kw = {}
        if fill:
            pdf.set_fill_color(*fill); kw["fill"] = True
        pdf.multi_cell(0, lh, fa(t), align=align, **kw)
    def code(lines):
        pdf.ln(1)
        pdf.set_fill_color(24, 26, 32)
        x = pdf.l_margin; w = pdf.w - pdf.l_margin - pdf.r_margin
        h = 5.6 * len(lines) + 4
        if pdf.get_y() + h > pdf.h - 20:
            pdf.add_page()
        y = pdf.get_y()
        pdf.rect(x, y, w, h, style="F")
        pdf.set_xy(x + 3, y + 2)
        pdf.set_font("courier", "", 9.5)
        pdf.set_text_color(220, 230, 220)
        for ln in lines:
            pdf.set_x(x + 3)
            pdf.cell(w - 6, 5.6, ln, new_x="LMARGIN", new_y="NEXT")
        pdf.set_y(y + h + 2)
        pdf.set_text_color(30, 30, 30)
    for b in blocks:
        k = b[0]
        if k == "cover":
            pdf.add_page()
            pdf.ln(28)
            R(b[1], 26, True, (18, 52, 110), "C", 13)
            pdf.ln(3)
            R(b[2], 15, False, (70, 70, 70), "C", 9)
            pdf.ln(8)
            R(b[3], 11.5, False, (90, 90, 90), "C", 7)
        elif k == "h1":
            if pdf.page_no() == 0: pdf.add_page()
            if pdf.get_y() > 40: pdf.add_page()
            pdf.ln(2); pdf.set_fill_color(18, 52, 110)
            pdf.set_x(pdf.l_margin); pdf.set_font("doran", "B", 15); pdf.set_text_color(255,255,255)
            pdf.multi_cell(0, 10.5, fa("  " + b[1]), align="R", fill=True)
            pdf.set_text_color(30,30,30); pdf.ln(3)
        elif k == "h2":
            pdf.ln(2.5); R(b[1], 13, True, (18, 52, 110), lh=8)
        elif k == "h3":
            pdf.ln(1.5); R(b[1], 11.5, True, (60,60,60), lh=7)
        elif k == "p":
            R(b[1], 11, lh=6.8)
        elif k == "bullet":
            R("•  " + b[1], 11, lh=6.8)
        elif k == "code":
            code(b[1])
        elif k == "note":
            pdf.ln(1.5); R("نکته: " + b[1], 10.5, False, (120, 70, 0), fill=(255, 244, 214)); pdf.ln(1.5)
        elif k == "warn":
            pdf.ln(1.5); R("هشدار: " + b[1], 10.5, False, (150, 30, 20), fill=(253, 226, 222)); pdf.ln(1.5)
        elif k == "remember":
            pdf.ln(1.5); R("یادت باشد: " + b[1], 10.5, True, (20, 90, 50), fill=(220, 244, 226)); pdf.ln(1.5)
        elif k == "exercise":
            pdf.ln(1); R("تمرین: " + b[1], 11, False, (80, 30, 110), lh=6.8)
        elif k == "pagebreak":
            pdf.add_page()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    pdf.output(out_path)
    return out_path

if __name__ == "__main__":
    mod = sys.argv[1]; out = sys.argv[2]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    m = __import__(mod)
    build(m.BLOCKS, out, m.COURSE_TITLE if hasattr(m, "COURSE_TITLE") else "پایتون در ۳۰ روز")
    print("built", out)
