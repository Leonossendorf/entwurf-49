# -*- coding: utf-8 -*-
"""Baut downloads/Messintention-bestellen.pdf (ausfüllbar und zum Ausdrucken)."""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdfmetrics.registerFont(TTFont('T', 'C:/Windows/Fonts/arial.ttf')); pdfmetrics.registerFont(TTFont('B', 'C:/Windows/Fonts/arialbd.ttf'))
W, H = A4; L = 56; BR = W - 2 * L
ROT, BLAU, GRAU, INK, LIN = map(HexColor, ('#c12323', '#00a0e4', '#5c5c5b', '#1f2326', '#8e989c'))
c = canvas.Canvas(os.path.join(REPO, 'downloads', 'Messintention-bestellen.pdf'), pagesize=A4)
c.setTitle('Messintention bestellen – St. Petronilla Wettringen'); c.setAuthor('Katholische Kirchengemeinde St. Petronilla Wettringen'); c.setSubject('Formular'); c._doc.Catalog.Lang = '(de-DE)'
for i, f in enumerate((GRAU, ROT, BLAU)):
    c.setFillColor(f); c.rect(i * W / 3, H - 9, W / 3 + 1, 9, stroke=0, fill=1)
def t(x, y, s, f='T', g=11, k=INK): c.setFillColor(k); c.setFont(f, g); c.drawString(x, y, s)
t(L, H - 52, 'ST. PETRONILLA', 'B', 13, GRAU); t(L, H - 67, 'Katholische Kirchengemeinde in Wettringen und Bilk', 'T', 10, GRAU)
t(L, H - 112, 'Messintention bestellen', 'B', 25)
t(L, H - 134, 'Wir beten in der heiligen Messe für Ihre Verstorbenen oder in Ihrem Anliegen.')
def feld(name, label, x, y, b, h=26, mehr=False):
    t(x, y + h + 6, label, 'B', 10.5)
    c.acroForm.textfield(name=name, tooltip=label, x=x, y=y, width=b, height=h, fontName='Helvetica', fontSize=11, borderWidth=1, borderColor=LIN, fillColor=white, textColor=INK, fieldFlags='multiline' if mehr else '', maxlen=600)
def haken(name, label, x, y):
    c.acroForm.checkbox(name=name, tooltip=label, x=x, y=y, size=15, buttonStyle='check', borderWidth=1, borderColor=LIN, fillColor=white, textColor=INK); t(x + 22, y + 3.5, label)
y = H - 180; t(L, y, 'Die Messe ist', 'B', 10.5)
for n, l, x in (('verstorbene', 'für Verstorbene', L), ('lebende', 'für Lebende', L + 130), ('dank', 'zum Dank', L + 240), ('anliegen', 'in einem Anliegen', L + 335)): haken(n, l, x, y - 25)
feld('intention', 'Name oder Anliegen', L, H - 296, BR, 58, True)
h2 = (BR - 18) / 2
feld('termin', 'Gewünschter Tag und Uhrzeit', L, H - 350, h2); feld('ersatz', 'Ersatztermin', L + h2 + 18, H - 350, h2)
y = H - 380; t(L, y, 'Kirche', 'B', 10.5)
for n, l, x in (('petronilla', 'St. Petronilla, Wettringen', L), ('michael', 'St. Michael, Bilk', L + 185), ('egal', 'beides möglich', L + 325)): haken(n, l, x, y - 25)
feld('name', 'Ihr Name', L, H - 464, BR)
feld('telefon', 'Telefon', L, H - 518, h2); feld('mail', 'E-Mail', L + h2 + 18, H - 518, h2)
feld('bemerkung', 'Bemerkung', L, H - 604, BR, 58, True)
c.setFillColor(HexColor('#e7f5fc')); c.roundRect(L, H - 742, BR, 112, 6, stroke=0, fill=1)
t(L + 18, H - 654, 'Bitte im Pfarrbüro abgeben oder per E-Mail schicken', 'B', 12)
t(L + 18, H - 674, 'Pfarrbüro St. Petronilla, Haverkamp 1, 48493 Wettringen')
t(L + 18, H - 690, 'stpetronilla-wettringen@bistum-muenster.de · Telefon 02557 1276')
t(L + 18, H - 706, 'Montag und Mittwoch 9 bis 12 Uhr, Donnerstag 15 bis 17 Uhr')
t(L + 18, H - 728, 'Das Pfarrbüro stimmt den Termin mit Ihnen ab.', 'T', 10, GRAU)
t(L, 40, 'Ihre Angaben verarbeiten wir nach dem Gesetz über den Kirchlichen Datenschutz (KDG), nur für diese Bestellung.', 'T', 8.5, GRAU)
c.save(); print('Messintention-bestellen.pdf')
