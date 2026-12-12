# -*- coding: utf-8 -*-
"""Baut alle Seiten der Website St. Petronilla Wettringen.

Aufruf im Ordner repo:  python _bauen/bauen.py
Kopf, Menü und Fuß stehen nur hier. Die Startseite steht in _bauen/start.html,
die Gruppen in GRUPPEN weiter unten. Ordner mit _ veröffentlicht GitHub Pages nicht.
"""
import os, html

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
V = '17'  # Version für CSS/JS, bei Änderungen hochzählen
LIVE = 'https://www.youtube.com/@st.petronillawettringen2017/live'
TEL = '<a href="tel:+4925571276">02557 1276</a>'
MAIL_BUERO = 'stpetronilla-wettringen@bistum-muenster.de'


def e(s):
    return html.escape(s, quote=True)


def lies(name):
    with open(os.path.join(HIER, name), encoding='utf-8') as f:
        return f.read()


SYMBOLE = lies('symbole.svg')

MENUE = [
    ('Gottesdienste', [('Gottesdienstplan', '/#gottesdienste'), ('Livestream', LIVE), ('Termine', '/#termine'), ('Messintention bestellen', '/#downloads')]),
    ('Sakramente', [('Taufe', '/#taufe'), ('Erstkommunion', '/#erstkommunion'), ('Firmung', '/#firmung'), ('Hochzeit, Krankheit, Trauer', '/#anliegen')]),
    ('Gruppen und Verbände', [('Alle Gruppen', '/#gruppen'), ('Messdiener', '/messdiener/'), ('Sternsinger', '/sternsinger/'), ('Jugendzentrum Juzi', '/juzi/'), ('Chöre', '/#g-choere')]),
    ('Gemeindeleben', [('Neuigkeiten', '/#neues'), ('Kitas und Familienzentrum', '/#einrichtungen'), ('Geschichte', '/#geschichte'), ('Downloads und Formulare', '/#downloads')]),
    ('Pfarrzentren', [('Pfarrzentrum St. Petronilla', '/#pfarrzentrum'), ('Franz-von-Assisi-Haus, Bilk', '/#franz-von-assisi-haus')]),
    ('Ansprechpartner', [('Pfarrbüro', '/#kontakt'), ('Seelsorger', '/#seelsorge'), ('Nachricht schreiben', '/#nachricht'), ('Kirchen und Orte', '/#orte')]),
]


def menue_html():
    out = []
    for titel, eintraege in MENUE:
        li = ''.join('<li><a href="%s">%s</a></li>' % (u, e(t)) for t, u in eintraege)
        out.append('      <div class="menue__gruppe"><h2>%s</h2><ul>%s</ul></div>' % (e(titel), li))
    return '\n'.join(out)


def seite(titel, beschreibung, inhalt, start=False):
    t = 'St. Petronilla Wettringen – Katholische Kirchengemeinde' if start else '%s – St. Petronilla Wettringen' % titel
    return '''<!doctype html>
<html lang="de-DE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>%(t)s</title>
<meta name="description" content="%(b)s">
<meta name="theme-color" content="#c12323">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/atkinson.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css?v=%(v)s">
<script>try{var a=JSON.parse(localStorage.getItem('stp-a11y')||'{}'),c=document.documentElement.classList;for(var k in a){if(a[k])c.add(k)}}catch(e){}</script>
</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt springen</a>

%(sym)s

<a class="live" id="live-leiste" href="%(live)s" rel="noopener" hidden><span class="live__punkt" aria-hidden="true"></span><span class="live__text" id="live-text">Livestream</span><span class="live__los"><span class="live__wort">Zum Livestream</span><svg aria-hidden="true"><use href="#i-pfeil"/></svg></span></a>

<header class="kopf" id="kopf">
  <div class="innen kopf__in">
    <a class="marke" href="/" aria-label="St. Petronilla, Katholische Kirche Wettringen, zur Startseite">
      <svg class="marke__bild" viewBox="10 0 830 594" aria-hidden="true"><use href="#logo"/></svg>
      <span class="marke__name">ST. PETRONILLA</span>
      <span class="marke__zeile">Katholische Kirche Wettringen</span>
    </a>
    <nav class="kopf__aktionen" aria-label="Schnellzugriff">
      <a class="kopflink kopflink--breit" href="/#gottesdienste">Gottesdienste</a>
      <a class="kopflink kopflink--breit" href="/#downloads">Downloads</a>
      <a class="kopflink kopflink--tel" href="tel:+4925571276" aria-label="Pfarrbüro anrufen: 02557 1276"><svg aria-hidden="true"><use href="#i-telefon"/></svg><span>02557 1276</span></a>
      <button class="kopfrund" type="button" id="a11y-knopf" aria-expanded="false" aria-controls="a11y-feld" aria-label="Barrierefreiheit" title="Barrierefreiheit"><svg aria-hidden="true"><use href="#i-a11y"/></svg></button>
      <button class="kopflink kopflink--menue" type="button" id="menue-knopf" aria-expanded="false" aria-controls="menue-feld"><svg aria-hidden="true"><use href="#i-menue"/></svg><span>Menü</span></button>
    </nav>
  </div>

  <div class="a11y" id="a11y-feld" role="dialog" aria-label="Seite anpassen" hidden>
    <div class="a11y__in">
      <div class="a11y__kopf"><h2 class="a11y__titel">Seite anpassen</h2><button class="a11y__zu" type="button" data-schliessen aria-label="Einstellungen schließen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button></div>
      <ul class="a11y__liste">
        <li><button class="schalter" type="button" data-klasse="gross" aria-pressed="false"><span class="schalter__text">Große Schrift</span><span class="schalter__zustand">aus</span><span class="schalter__spur" aria-hidden="true"></span></button></li>
        <li><button class="schalter" type="button" data-klasse="kontrast" aria-pressed="false"><span class="schalter__text">Starker Kontrast</span><span class="schalter__zustand">aus</span><span class="schalter__spur" aria-hidden="true"></span></button></li>
        <li><button class="schalter" type="button" data-klasse="zeilen" aria-pressed="false"><span class="schalter__text">Mehr Zeilenabstand</span><span class="schalter__zustand">aus</span><span class="schalter__spur" aria-hidden="true"></span></button></li>
        <li><button class="schalter" type="button" data-klasse="ruhig" aria-pressed="false"><span class="schalter__text">Bewegungen aus</span><span class="schalter__zustand">aus</span><span class="schalter__spur" aria-hidden="true"></span></button></li>
        <li><button class="schalter" type="button" id="vorlesen-knopf" aria-pressed="false"><span class="schalter__text">Seite vorlesen</span><span class="schalter__zustand">aus</span><span class="schalter__spur" aria-hidden="true"></span></button></li>
      </ul>
      <p class="a11y__fuss">Die Einstellungen bleiben beim nächsten Besuch erhalten. <a href="/barrierefreiheit.html">Erklärung zur Barrierefreiheit</a></p>
    </div>
  </div>

  <div class="klappfeld menue" id="menue-feld" hidden>
    <nav class="innen menue__in" aria-label="Hauptmenü">
%(menue)s
    </nav>
  </div>
</header>

<main id="inhalt">
%(inhalt)s
</main>

<footer class="fuss" style="--logo-grau:#fff;--logo-rot:#ff8a8a;--logo-blau:#6fd0f7">
  <div class="innen">
    <div class="fuss__raster">
      <div class="fuss__marke">
        <svg viewBox="10 0 830 594" aria-hidden="true"><use href="#logo"/></svg>
        <p><strong>Katholische Kirchengemeinde St. Petronilla</strong><br>Haverkamp 1, 48493 Wettringen<br><a href="tel:+4925571276">02557 1276</a> · <a href="mailto:%(mail)s">E-Mail</a></p>
      </div>
      <div><h2>Gottesdienste</h2><ul><li><a href="/#gottesdienste">Gottesdienstplan</a></li><li><a href="%(live)s">Livestream</a></li><li><a href="/#downloads">Downloads und Formulare</a></li><li><a href="/#anliegen">Sakramente</a></li></ul></div>
      <div><h2>Gemeinde</h2><ul><li><a href="/#gruppen">Gruppen und Verbände</a></li><li><a href="/#einrichtungen">Kitas und Familienzentrum</a></li><li><a href="/#pfarrzentrum">Pfarrzentren</a></li><li><a href="/#kontakt">Ansprechpartner</a></li></ul></div>
      <div><h2>Rechtliches</h2><ul><li><a href="/impressum.html">Impressum</a></li><li><a href="/datenschutz.html">Datenschutz</a></li><li><a href="/barrierefreiheit.html">Erklärung zur Barrierefreiheit</a></li><li><a href="https://www.bistum-muenster.de" rel="noopener">Bistum Münster</a></li></ul></div>
    </div>
    <div class="fuss__klein">
      <p>Fotos der Kirchen über Wikimedia Commons: Südseite und Ortsansicht von Chala123 (<a href="https://creativecommons.org/licenses/by-sa/3.0/deed.de" rel="noopener">CC BY-SA 3.0</a>), Turm von Elelicht (<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de" rel="noopener">CC BY-SA 4.0</a>), Nordseite von Rauenstein (<a href="https://creativecommons.org/licenses/by-sa/2.5/deed.de" rel="noopener">CC BY-SA 2.5</a>), St. Michael in Bilk von Zumthie (gemeinfrei).</p>
    </div>
  </div>
</footer>

<div class="vorlesen-leiste" id="vorlesen-leiste" hidden role="status"><span id="vorlesen-text">Die Seite wird vorgelesen.</span><button type="button" id="vorlesen-stopp">Anhalten</button></div>
<script src="/js/site.js?v=%(v)s"></script>
</body>
</html>
''' % dict(t=e(t), b=e(beschreibung), v=V, sym=SYMBOLE.strip(), live=LIVE, menue=menue_html(), inhalt=inhalt.strip(), mail=MAIL_BUERO)


# ---------------------------------------------------------------- Bausteine

def bild(name, alt, b, h, extra=''):
    return ('<picture><source srcset="/img/%s.webp" type="image/webp"><img src="/img/%s.jpg" width="%d" height="%d" alt="%s" loading="lazy"%s></picture>'
            % (name, name, b, h, e(alt), extra))


def kopf(titel, satz, farbe='blau', zurueck=None, knoepfe=''):
    z = '<p class="seitenkopf__zurueck"><a href="%s">%s</a></p>' % zurueck if zurueck else ''
    return '''<section class="seitenkopf seitenkopf--%s">
  <div class="innen">
    %s<h1>%s</h1>
    <p class="seitenkopf__satz">%s</p>%s
  </div>
  <svg class="seitenkopf__welle" viewBox="0 0 60 16" aria-hidden="true"><use href="#i-welle"/></svg>
</section>''' % (farbe, z, e(titel), satz, ('\n    <div class="seitenkopf__knoepfe">%s</div>' % knoepfe) if knoepfe else '')


def knopf(text, url, symbol='i-pfeil', art=''):
    return '<a class="knopf %s" href="%s"%s><svg aria-hidden="true"><use href="#%s"/></svg>%s</a>' % (
        art, url, ' rel="noopener"' if url.startswith('http') else '', symbol, e(text))


# ---------------------------------------------------------------- Gruppen
# kat: kinder, jugend, erwachsene, musik, senioren, welt
# insta/fb/web: direkte Links der Gruppe. seite: eigene Unterseite, bisher nur Messdiener, Sternsinger, Juzi
# (Entwürfe für alle anderen: git-Tag unterseiten-stand-2026-12-11).
KAT = {'kinder': ('Kinder und Familien', 'blau'), 'jugend': ('Jugend', 'rot'), 'erwachsene': ('Erwachsene', 'grau'),
       'musik': ('Musik', 'blau'), 'senioren': ('Senioren und Hilfe', 'grau'), 'welt': ('Weltkirche', 'rot')}

GRUPPEN = [
    dict(slug='messdiener',
         name='Messdiener Wettringen',
         kat='jugend',
         kurz='Dienst am Altar, Gruppenstunden, Himmelfahrtslager und viele Aktionen übers Jahr.',
         kontakt='<a href="mailto:messdienerwettringen@gmail.com">messdienerwettringen@gmail.com</a>',
         insta='messdienerwettringen',
         fb='https://www.facebook.com/MessdienerWettringen/',
         seite='/messdiener/'),
    dict(slug='sternsinger',
         name='Sternsinger',
         kat='kinder jugend',
         kurz='Rund um den Jahreswechsel bringen Kinder den Segen in die Häuser und sammeln für Kinder in aller Welt.',
         kontakt='Judith Berger, <a href="tel:+491705843275">0170 5843275</a> · <a href="mailto:sternsinger.wettringen@web.de">sternsinger.wettringen@web.de</a>',
         web=('sternsinger.de', 'https://www.sternsinger.de'),
         seite='/sternsinger/'),
    dict(slug='juzi',
         name='Jugendzentrum Juzi',
         kat='jugend',
         kurz='Die offene Jugendeinrichtung im Ort, im Untergeschoss des Pfarrzentrums.',
         wann='Mo bis Mi 14:30 bis 19 Uhr, Do 16:30 bis 21 Uhr<br>Werninghoker Straße 1, Untergeschoss des Pfarrzentrums',
         kontakt='Katja Wüller, <a href="tel:+4915120233378">0151 20233378</a>',
         seite='/juzi/',
         insta='juzi_wettringen'),
    dict(slug='kljb',
         name='KLJB Wettringen',
         kat='jugend',
         kurz='Rund 160 Jugendliche und junge Erwachsene ab 16 Jahren in der Katholischen Landjugendbewegung.',
         kontakt='<a href="mailto:kljb-wettringen@gmx.de">kljb-wettringen@gmx.de</a>',
         insta='kljb_wettringen',
         web=('kljb-wettringen.de', 'https://kljb-wettringen.de/')),
    dict(slug='pfadfinder',
         name='Pfadfinder Wettringen',
         kat='jugend',
         kurz='Wöchentliche Gruppenstunde ab der vierten Klasse, Höhepunkt ist das zweiwöchige Sommerlager.',
         kontakt='1. Vorsitzende Ina Viering, 2. Vorsitzender Marc-Ole Treuenberg · <a href="mailto:pfadfinder.wettringen@gmail.com">pfadfinder.wettringen@gmail.com</a>',
         insta='pfadfinder_wettringen',
         web=('pfadfinder-wettringen.de', 'https://www.pfadfinder-wettringen.de/'),
         fb='https://www.facebook.com/people/Pfadfinder-Wettringen/100064772704473/'),
    dict(slug='weiter',
         name='#weiter',
         kat='jugend',
         kurz='Einmal im Monat eine Aktion für Jugendliche ab 15, organisiert von Jugendlichen aus St. Dionysius Rheine.',
         web=('firmungmitdir.de/weiter', 'https://www.firmungmitdir.de/weiter/')),
    dict(slug='kfd',
         name='kfd St. Petronilla',
         kat='erwachsene',
         kurz='Jahresprogramm für Frauen jeden Alters: Kulturfrühstück, Ausflüge, religiöse Angebote, Kurse.',
         kontakt='Ute Schmees, <a href="tel:+4925577042">02557 7042</a> · Christa Potthoff, <a href="tel:+4925577716">02557 7716</a>'),
    dict(slug='kinderkleiderboerse',
         name='Kinderkleiderbörse der kfd',
         kat='kinder erwachsene',
         kurz='Secondhand rund ums Kind, der Erlös geht zu hundert Prozent an einen guten Zweck.',
         wann='Je ein Sonntag im März und im September, Schulzentrum, Bültstraße 2',
         kontakt='Britta Diesen, <a href="tel:+49255798888">02557 98888</a>'),
    dict(slug='kolping',
         name='Kolpingsfamilie Wettringen',
         kat='erwachsene',
         kurz='Gemeinschaft, Bildung und Engagement vor Ort.',
         web=('Seite der Kolpingsfamilie', 'https://vor-ort.kolping.de/kolpingsfamilie-wettringen/'),
         kontakt='Ingrid Hermes, <a href="tel:+4925571741">02557 1741</a>'),
    dict(slug='frauentreff',
         name='Internationaler Frauentreff',
         kat='erwachsene',
         kurz='Seit 2014 treffen sich Frauen aller Nationen und Religionen, um sich kennenzulernen und gemeinsam etwas zu unternehmen.',
         wann='Dritter Montag im Monat, 20 Uhr, Pfarrzentrum, Werninghoker Straße 1',
         kontakt='Britta Diesen, <a href="tel:+49255798888">02557 98888</a>'),
    dict(slug='buecherei',
         name='Bücherei KÖB St. Petronilla',
         kat='erwachsene kinder',
         kurz='Einige tausend Bücher, Hörbücher, Spiele und DVDs, betreut von 17 Ehrenamtlichen.',
         wann='Sonntag 10 bis 12 Uhr, Mittwoch 15 bis 18 Uhr, Donnerstag 17 bis 19 Uhr, Pfarrzentrum, Werninghoker Straße 1',
         kontakt='<a href="tel:+4925574169500">02557 4169500</a> (während der Öffnungszeiten) · <a href="mailto:buecherei-wettringen@bistum-muenster.de">buecherei-wettringen@bistum-muenster.de</a>',
         insta='buecherei_wettringen',
         fb='https://www.facebook.com/buechereiwettringen/'),
    dict(slug='choere',
         name='Chöre und Singgruppen',
         kat='musik kinder',
         kurz='Petronillachor, Projekt-Chor, Singschar und die Michaelspatzen in Bilk.',
         wann='Petronillachor: dienstags 19:30 Uhr, Pfarrzentrum<br>Projekt-Chor: mittwochs 19:30 Uhr, Pfarrzentrum<br>Singschar: dienstags 17 bis 18 Uhr, Pfarrzentrum<br>Michaelspatzen: dienstags 17 bis 17:45 Uhr, Franz-von-Assisi-Haus, Bilk',
         kontakt='Über das Pfarrbüro, <a href="tel:+4925571276">02557 1276</a>'),
    dict(slug='elisabeth-konferenz',
         name='Caritas Elisabeth-Konferenz',
         kat='senioren',
         kurz='Seniorenarbeit, Begleitung ausländischer Familien, Verbindung zum Elisabethstift und zum Marienheim.',
         kontakt='Anna Mieves, <a href="tel:+4925571083">02557 1083</a>'),
    dict(slug='seniorenstuebchen',
         name='Seniorenstübchen und Doppelkopf',
         kat='senioren',
         kurz='Kaffee trinken, spielen und beisammen sein.',
         wann='Montags 15 Uhr, Pfarrzentrum, Werninghoker Straße 1',
         kontakt='Über das Pfarrbüro, <a href="tel:+4925571276">02557 1276</a>'),
    dict(slug='seniorengemeinschaft-bilk',
         name='Seniorengemeinschaft Bilk',
         kat='senioren',
         kurz='Treffen mit wechselndem Programm im Franz-von-Assisi-Haus.',
         wann='Erster Mittwoch im Monat, Franz-von-Assisi-Haus in Bilk',
         kontakt='Annemarie Hüwe, <a href="tel:+4925571079">02557 1079</a>'),
    dict(slug='trauerbesuchskreis',
         name='Trauerbesuchskreis',
         kat='senioren',
         kurz='Etwa sechs Wochen nach einem Trauerfall bietet der Kreis den Angehörigen einen Besuch an.',
         kontakt='Gisela Fernströning, <a href="tel:+4925571888">02557 1888</a> · Ingrid Lohaus, <a href="tel:+4925571852">02557 1852</a>'),
    dict(slug='taufbegleitkreis',
         name='Taufbegleitkreis',
         kat='kinder',
         kurz='Begleitet Tauffamilien und pflanzt jedes Jahr einen Taufbaum für die Täuflinge.',
         kontakt='Über das Pfarrbüro, <a href="tel:+4925571276">02557 1276</a>'),
    dict(slug='st-kizito',
         name='Partnergemeinde St. Kizito, Ghana',
         kat='welt',
         kurz='Der Ghanakreis unterstützt Schulen, Kindergärten und Brunnen in Kpandai und den Außengemeinden.',
         kontakt='Über das Pfarrbüro, <a href="tel:+4925571276">02557 1276</a>'),
    dict(slug='kalembe',
         name='Mädchenschule Kalembe, Kongo',
         kat='welt',
         kurz='Grund- und Berufsschule für Mädchen und junge Mütter, getragen von Spenden aus Wettringen.',
         kontakt='Förderverein, <a href="tel:+4925577077">02557 7077</a> · <a href="mailto:Maedchenschule-Kalembe@gmx.de">Maedchenschule-Kalembe@gmx.de</a>',
         web=('kalembe.de', 'https://www.kalembe.de/')),
    dict(slug='indien',
         name='Indien-Schulprojekt',
         kat='welt',
         kurz='Patenschaften für Mädchen und Hilfe für Schulen in der Heimat von Pfarrer Ravi.',
         kontakt='Pfarrer Ravi, <a href="tel:+4915738318663">01573 8318663</a>'),
]


def gruppen_karte(g):
    farbe = KAT[g['kat'].split()[0]][1]
    links = ''
    if g.get('seite'):
        links += '<a class="glink glink--seite" href="%s">Zur Seite<span class="versteckt"> %s</span><svg aria-hidden="true"><use href="#i-pfeil"/></svg></a>' % (g['seite'], e(g['name']))
    if g.get('insta'):
        links += '<a class="glink glink--insta" href="https://www.instagram.com/%s/" rel="noopener" aria-label="%s auf Instagram"><svg aria-hidden="true"><use href="#i-insta"/></svg>Instagram</a>' % (g['insta'], e(g['name']))
    if g.get('fb'):
        links += '<a class="glink" href="%s" rel="noopener" aria-label="%s auf Facebook">Facebook</a>' % (g['fb'], e(g['name']))
    if g.get('web'):
        t, u = g['web']
        links += '<a class="glink" href="%s"%s>%s</a>' % (u, ' rel="noopener"' if u.startswith('http') else '', e(t))
    return ('<article class="gruppe gruppe--%s" id="g-%s" data-kat="%s"><h3>%s</h3><p>%s</p>%s%s%s</article>'
            % (farbe, g['slug'], g['kat'], e(g['name']), e(g['kurz']),
               '<p class="gruppe__wann">%s</p>' % g['wann'] if g.get('wann') else '',
               '<p class="gruppe__kontakt">%s</p>' % g['kontakt'] if g.get('kontakt') else '',
               '<p class="gruppe__links">%s</p>' % links if links else ''))


def insta_leiste():
    return ''.join('<li><a href="https://www.instagram.com/%s/" rel="noopener"><svg aria-hidden="true"><use href="#i-insta"/></svg><span><strong>%s</strong>@%s</span></a></li>'
                   % (g['insta'], e(g['name'].replace(' Wettringen', '').replace('Bücherei KÖB St. Petronilla', 'Bücherei').replace('Jugendzentrum ', '')), g['insta']) for g in GRUPPEN if g.get('insta'))


def filter_chips():
    return '<li><button class="chip" type="button" data-kat="alle" aria-pressed="true">Alle</button></li>' + ''.join(
        '<li><button class="chip" type="button" data-kat="%s" aria-pressed="false">%s</button></li>' % (k, e(v[0])) for k, v in KAT.items())


DATEIEN = [
    ('Messe', [('Messintention bestellen', 'Messintention-bestellen.pdf', 'zum Ausfüllen')]),
    ('Sternsinger 2027', [('Termine und Checkliste', '2027Termine.pdf', ''), ('Anmeldung und Einverständnis', '2027Anmeldung.pdf', ''),
                          ('Brief an die Eltern', '2027Eltern.pdf', ''), ('Segenstext für den Hausbesuch', '2027SegenstextHausbesuch.pdf', '')]),
    ('Friedhof', [('Friedhofsordnung', 'Friedhofsordnung-St.-Petronilla.pdf', ''), ('Gebührenordnung', 'Gebuehrenordnung-St.-Petronilla.pdf', '')]),
]


def dateien_liste(liste):
    return '<ul class="dateien">' + ''.join(
        '<li><a href="/downloads/%s"><svg aria-hidden="true"><use href="#i-datei"/></svg>%s<small>PDF%s</small></a></li>' % (d, e(t), ', ' + z if z else '') for t, d, z in liste) + '</ul>'


def dateien_html():
    return ''.join('<div class="dl"><h3>%s</h3>%s</div>' % (e(t), dateien_liste(l)) for t, l in DATEIEN)


# ---------------------------------------------------------------- Seiten neben der Startseite
SEITEN = {
    'impressum.html': ('Impressum', 'Impressum der Katholischen Kirchengemeinde St. Petronilla Wettringen.',
                       kopf('Impressum', 'Angaben nach § 5 Digitale-Dienste-Gesetz (DDG) und § 18 Medienstaatsvertrag (MStV).', 'grau') + lies('impressum.html')),
    'datenschutz.html': ('Datenschutz', 'Datenschutzerklärung nach dem Gesetz über den Kirchlichen Datenschutz (KDG).',
                         kopf('Datenschutz', 'Datenschutzerklärung nach dem Gesetz über den Kirchlichen Datenschutz (KDG).', 'grau') + lies('datenschutz.html')),
    'barrierefreiheit.html': ('Erklärung zur Barrierefreiheit', 'Wie barrierefrei diese Website ist und wie Sie uns Barrieren melden können.',
                              kopf('Erklärung zur Barrierefreiheit', 'Wie barrierefrei diese Website ist und wie Sie uns Barrieren melden können.', 'grau') + lies('barrierefreiheit.html')),
    'messdiener/index.html': ('Messdiener', 'Messdiener Wettringen: Dienst am Altar, Himmelfahrtslager und Aktionen das ganze Jahr.', lies('messdiener.html')),
    'sternsinger/index.html': ('Sternsinger', 'Sternsinger in Wettringen: Termine, Anmeldung und Unterlagen zur Aktion 2027.',
                               lies('sternsinger.html').replace('%%DATEIEN%%', dateien_liste(DATEIEN[1][1]))),
    'juzi/index.html': ('Jugendzentrum Juzi', 'Juzi Wettringen: offener Treff für Kinder und Jugendliche, Öffnungszeiten und Kontakt.', lies('juzi.html')),
    '404.html': ('Seite nicht gefunden', 'Diese Seite gibt es nicht.',
                 kopf('Diese Seite gibt es nicht', 'Alles Wichtige finden Sie auf der Startseite.', 'grau', None, knopf('Zur Startseite', '/', 'i-pfeil', 'knopf--rot'))),
}


def schreibe(pfad, text):
    os.makedirs(os.path.dirname(os.path.join(REPO, pfad)), exist_ok=True)
    with open(os.path.join(REPO, pfad), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    start = lies('start.html')
    for marke, inhalt in (('%%ANSPRECHPARTNER%%', lies('ansprechpartner.html')), ('%%CHIPS%%', filter_chips()), ('%%INSTA%%', insta_leiste()),
                          ('%%GRUPPEN%%', ''.join(gruppen_karte(g) for g in GRUPPEN)), ('%%DATEIEN%%', dateien_html())):
        assert marke in start, marke
        start = start.replace(marke, inhalt)
    schreibe('index.html', seite('', 'Katholische Kirchengemeinde St. Petronilla in Wettringen und Bilk: Gottesdienste, Livestream, Gruppen und Ansprechpartner.', start, start=True))
    for pfad, (t, b, inhalt) in SEITEN.items():
        schreibe(pfad, seite(t, b, inhalt))
    print('gebaut:', 1 + len(SEITEN), 'Seiten')


if __name__ == '__main__':
    main()
