# -*- coding: utf-8 -*-
"""Baut alle Seiten der Website St. Petronilla Wettringen.

Aufruf im Ordner repo:  python _bauen/bauen.py
Kopf, Menü und Fuß stehen nur hier. Die Startseite steht in _bauen/start.html,
die Gruppen in GRUPPEN weiter unten. Ordner mit _ veröffentlicht GitHub Pages nicht.
"""
import os, html

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
V = '13'  # Version für CSS/JS, bei Änderungen hochzählen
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
    ('Gottesdienste', [('Gottesdienstplan', '/#gottesdienste'), ('Livestream', '/livestream/'), ('Termine', '/#termine'), ('Downloads', '/downloads/')]),
    ('Sakramente', [('Taufe', '/sakramente/taufe/'), ('Erstkommunion', '/sakramente/erstkommunion/'), ('Firmung', '/sakramente/firmung/'), ('Hochzeit, Krankheit, Trauer', '/sakramente/')]),
    ('Gruppen und Verbände', [('Alle Gruppen', '/gruppen/'), ('Messdiener', '/gruppen/messdiener/'), ('Sternsinger', '/gruppen/sternsinger/'), ('Jugendzentrum Juzi', '/gruppen/juzi/'), ('Chöre', '/gruppen/choere/')]),
    ('Gemeindeleben', [('Neuigkeiten', '/#neues'), ('Kitas und Familienzentrum', '/kitas/'), ('Weltkirche', '/gruppen/#welt'), ('Geschichte', '/#geschichte')]),
    ('Pfarrzentren', [('Pfarrzentrum St. Petronilla', '/pfarrzentren/pfarrzentrum-st-petronilla/'), ('Franz-von-Assisi-Haus, Bilk', '/pfarrzentren/franz-von-assisi-haus/')]),
    ('Ansprechpartner', [('Pfarrbüro', '/ansprechpartner/'), ('Seelsorger', '/ansprechpartner/#seelsorge'), ('Nachricht schreiben', '/ansprechpartner/#nachricht'), ('Kirchen und Orte', '/ansprechpartner/#orte')]),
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

<a class="live" id="live-leiste" href="%(live)s" rel="noopener" hidden><span class="live__punkt" aria-hidden="true"></span><span class="live__text" id="live-text">Livestream</span><span class="live__los">Zum Livestream<svg aria-hidden="true"><use href="#i-pfeil"/></svg></span></a>

<header class="kopf" id="kopf">
  <div class="innen kopf__in">
    <a class="marke" href="/" aria-label="St. Petronilla, Katholische Kirche Wettringen, zur Startseite">
      <svg class="marke__bild" viewBox="10 0 830 594" aria-hidden="true"><use href="#logo"/></svg>
      <span class="marke__name">ST. PETRONILLA</span>
      <span class="marke__zeile">Katholische Kirche Wettringen</span>
    </a>
    <nav class="kopf__aktionen" aria-label="Schnellzugriff">
      <a class="kopflink kopflink--breit" href="/#gottesdienste">Gottesdienste</a>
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
      <div><h2>Gottesdienste</h2><ul><li><a href="/#gottesdienste">Gottesdienstplan</a></li><li><a href="/livestream/">Livestream</a></li><li><a href="/downloads/">Downloads</a></li><li><a href="/sakramente/">Sakramente</a></li></ul></div>
      <div><h2>Gemeinde</h2><ul><li><a href="/gruppen/">Gruppen und Verbände</a></li><li><a href="/kitas/">Kitas und Familienzentrum</a></li><li><a href="/pfarrzentren/pfarrzentrum-st-petronilla/">Pfarrzentren</a></li><li><a href="/ansprechpartner/">Ansprechpartner</a></li></ul></div>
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


def schluss(wort, satz, knopf_text, knopf_url, bildname='kirche-nord', alt='Die Pfarrkirche St. Petronilla von Norden, mit Bäumen auf dem Kirchplatz', b=1600, h=1333):
    return '''<section class="schluss">
  <div class="schluss__bild">%s</div>
  <div class="schluss__text">
    <h2>%s</h2>
    <p>%s</p>
    <a class="knopf knopf--gross" href="%s">%s<svg aria-hidden="true"><use href="#i-pfeil"/></svg></a>
  </div>
</section>''' % (bild(bildname, alt, b, h), e(wort), satz, knopf_url, e(knopf_text))


def fakten(zeilen):
    """zeilen: Liste (Überschrift, HTML)"""
    return '<dl class="fakten">' + ''.join('<dt>%s</dt><dd>%s</dd>' % (e(k), v) for k, v in zeilen if v) + '</dl>'


def knopf(text, url, symbol='i-pfeil', art=''):
    return '<a class="knopf %s" href="%s"%s><svg aria-hidden="true"><use href="#%s"/></svg>%s</a>' % (
        art, url, ' rel="noopener"' if url.startswith('http') else '', symbol, e(text))


def textseite(absaetze):
    return ''.join(a if a.lstrip().startswith('<') else '<p>%s</p>' % a for a in absaetze)


# ---------------------------------------------------------------- Gruppen
# kat: kinder, jugend, erwachsene, musik, senioren, welt
KAT = {'kinder': ('Kinder und Familien', 'blau'), 'jugend': ('Jugend', 'rot'), 'erwachsene': ('Erwachsene', 'grau'),
       'musik': ('Musik', 'blau'), 'senioren': ('Senioren und Hilfe', 'grau'), 'welt': ('Weltkirche', 'rot')}
PZ = '<a href="/pfarrzentren/pfarrzentrum-st-petronilla/">Pfarrzentrum</a>, Werninghoker Straße 1'
FVA = '<a href="/pfarrzentren/franz-von-assisi-haus/">Franz-von-Assisi-Haus</a> in Bilk'

GRUPPEN = [
    dict(slug='messdiener', name='Messdiener Wettringen', kat='jugend',
         kurz='Dienst am Altar, Gruppenstunden, Himmelfahrtslager und viele Aktionen übers Jahr.',
         satz='Wir dienen in den Gottesdiensten am Altar und erleben übers Jahr viel zusammen. Jeder ist willkommen.',
         text=['In erster Linie sind wir Messdienerinnen und Messdiener für den Dienst in der Kirche da. Wir bringen aber nicht nur die Gaben zum Altar, sondern haben auch viel Spaß in den Gruppenstunden und bei den Aktionen, die sich über das ganze Jahr verteilen.',
               'Das Jahr beginnt mit der langen Nacht der Messdiener. Im Februar bringen wir bei der Valentinsaktion Herzen und Rosen zu den Beschenkten nach Hause. Höhepunkt ist das Himmelfahrtslager: vier Tage, jedes Jahr unter einem anderen Motto.',
               'In den Sommerferien gestalten wir einen Tag der Ferienspaßaktion für alle Wettringer Kinder, im September geht es zur Dankeschönfahrt in ein Spaßbad oder einen Freizeitpark. Im Herbst können alle Interessierten beim Kennenlernen hereinschnuppern.',
               'Beim Budenzauber verkaufen wir im Winter Reibeplätzchen mit Apfelmus, im Dezember folgt die Plätzchenaktion.'],
         kontakt='<a href="mailto:messdienerwettringen@gmail.com">messdienerwettringen@gmail.com</a>',
         insta='messdienerwettringen', fb='https://www.facebook.com/MessdienerWettringen/'),
    dict(slug='sternsinger', name='Sternsinger', kat='kinder jugend',
         kurz='Rund um den Jahreswechsel bringen Kinder den Segen in die Häuser und sammeln für Kinder in aller Welt.',
         satz='Für ein paar Tage Königin oder König sein, Gutes tun und sich für Kinder in aller Welt einsetzen.',
         text=['Rund um den Jahreswechsel machen sich die kleinen und großen Königinnen und Könige in Wettringen auf den Weg zu den Menschen, bringen den Segen für das neue Jahr und sammeln Spenden für Gleichaltrige in aller Welt. Dazu suchen sie jedes Jahr weitere Kinder, die mitmachen möchten, und Erwachsene, die bei der Vorbereitung helfen und die Gruppen begleiten.',
               'Das Leitwort der Aktion Dreikönigssingen 2027 heißt „Gutes Essen, starke Kinder – Sternsingen für gesunde Ernährung“, das Beispielland ist Guatemala. Getragen wird die Aktion vom Kindermissionswerk „Die Sternsinger“ und vom BDKJ.',
               '<h2>Termine zur Aktion 2027</h2><ul class="liste"><li><strong>Montag, 28. Dezember 2026, 17 Uhr:</strong> Vorbereitungstreffen in der Kirche St. Petronilla, danach im Juzi</li><li><strong>Dienstag, 5. Januar 2027, 8:30 Uhr:</strong> Aussendungsgottesdienst in St. Petronilla, danach sind die Sternsinger unterwegs</li><li><strong>Montag, 11. Januar 2027, 17 Uhr:</strong> geliehene Kostüme gewaschen im Juzi zurückgeben</li></ul>',
               'Wer ein Kostüm braucht, schreibt bitte bis zum 15. Dezember eine kurze Nachricht an <a href="mailto:sternsinger.wettringen@web.de">sternsinger.wettringen@web.de</a>.',
               '<h2>Zum Herunterladen</h2><ul class="dateien"><li><a href="/downloads/2027Termine.pdf"><svg aria-hidden="true"><use href="#i-datei"/></svg>Termin- und Checkliste 2027</a></li><li><a href="/downloads/2027Anmeldung.pdf"><svg aria-hidden="true"><use href="#i-datei"/></svg>Anmeldung und Einverständniserklärung</a></li><li><a href="/downloads/2027Eltern.pdf"><svg aria-hidden="true"><use href="#i-datei"/></svg>Brief an die Eltern</a></li><li><a href="/downloads/2027SegenstextHausbesuch.pdf"><svg aria-hidden="true"><use href="#i-datei"/></svg>Segenstext für den Hausbesuch</a></li></ul>'],
         kontakt='Judith Berger, <a href="tel:+491705843275">0170 5843275</a><br><a href="mailto:sternsinger.wettringen@web.de">sternsinger.wettringen@web.de</a>',
         web=('sternsinger.de', 'https://www.sternsinger.de')),
    dict(slug='juzi', name='Jugendzentrum Juzi', kat='jugend',
         kurz='Die offene Jugendeinrichtung im Ort, im Untergeschoss des Pfarrzentrums.',
         satz='Der Treffpunkt für Jugendliche mitten in Wettringen: die einzige offene Jugendeinrichtung im Ort.',
         text=['Das Juzi liegt zentral in der Ortsmitte an der Werninghoker Straße 1. Die Räume im Untergeschoss des Pfarrzentrums sind Treffpunkt für Jugendliche und die einzige offene Einrichtung dieser Art in Wettringen.',
               'Hier treffen sich auch die Sternsinger zur Anmeldung und Vorbereitung.'],
         wo=PZ + ', Untergeschoss', kontakt='Katja Wüller, <a href="tel:+4915120233378">0151 20233378</a>'),
    dict(slug='kljb', name='KLJB Wettringen', kat='jugend',
         kurz='Rund 160 Jugendliche und junge Erwachsene ab 16 Jahren in der Katholischen Landjugendbewegung.',
         satz='Die Katholische Landjugendbewegung: rund 160 Jugendliche und junge Erwachsene ab 16 Jahren.',
         text=['Zum Jahr der KLJB Wettringen gehören Jugendkreuzweg und Wallfahrt, dazu kommt die Partnerschaft mit dem Caritas-Elisabethstift.'],
         kontakt='<a href="mailto:kljb-wettringen@gmx.de">kljb-wettringen@gmx.de</a>',
         insta='kljb_wettringen', web=('kljb-wettringen.de', 'https://kljb-wettringen.de/')),
    dict(slug='pfadfinder', name='Pfadfinder Wettringen', kat='jugend',
         kurz='Wöchentliche Gruppenstunde ab der vierten Klasse, Höhepunkt ist das zweiwöchige Sommerlager.',
         satz='Gruppenstunden jede Woche, Aktionen das ganze Jahr und als Höhepunkt das Sommerlager.',
         text=['Bei den Pfadfindern gibt es jede Woche eine Gruppenstunde. Aufgenommen werden Kinder ab der vierten Klasse.',
               'Jährliches Highlight ist das zweiwöchige Sommerlager. Dazu kommen übers Jahr viele große und kleine Aktionen, etwa eine Kanutour bei der Ferienspaßaktion, die Weihnachtsbaumaktion, der Nikolausmarkt und die Osteraktion.',
               'Das Sommerlager 2027 ist vom 16. bis 27. August.'],
         kontakt='1. Vorsitzende Ina Viering, 2. Vorsitzender Marc-Ole Treuenberg<br><a href="mailto:pfadfinder.wettringen@gmail.com">pfadfinder.wettringen@gmail.com</a>',
         insta='pfadfinder_wettringen', web=('pfadfinder-wettringen.de', 'https://www.pfadfinder-wettringen.de/')),
    dict(slug='weiter', name='#weiter', kat='jugend',
         kurz='Einmal im Monat eine Aktion für Jugendliche ab 15, organisiert von Jugendlichen aus St. Dionysius Rheine.',
         satz='Monatliche Angebote für Jugendliche ab 15 Jahren im Pastoralen Raum.',
         text=['Einmal im Monat gibt es eine Aktion für Jugendliche ab 15 Jahren. Organisiert wird #weiter von Jugendlichen aus St. Dionysius in Rheine, eingeladen sind auch alle aus Wettringen.'],
         web=('firmungmitdir.de/weiter', 'https://www.firmungmitdir.de/weiter/')),
    dict(slug='kfd', name='kfd St. Petronilla', kat='erwachsene',
         kurz='Jahresprogramm für Frauen jeden Alters: Kulturfrühstück, Ausflüge, religiöse Angebote, Kurse.',
         satz='Die Katholische Frauengemeinschaft: Gemeinschaft, Glaube und Programm für Frauen jeden Alters.',
         text=['Die kfd St. Petronilla bietet übers Jahr ein Programm für Frauen jeden Alters: Kulturfrühstück, Ausflüge, religiöse Angebote und Kurse.',
               'Zweimal im Jahr organisiert die kfd außerdem die <a href="/gruppen/kinderkleiderboerse/">Kinderkleiderbörse</a>.'],
         kontakt='Ute Schmees, <a href="tel:+4925577042">02557 7042</a><br>Christa Potthoff, <a href="tel:+4925577716">02557 7716</a>'),
    dict(slug='kinderkleiderboerse', name='Kinderkleiderbörse der kfd', kat='kinder erwachsene',
         kurz='Secondhand rund ums Kind, der Erlös geht zu hundert Prozent an einen guten Zweck.',
         satz='Secondhand rund ums Kind, zweimal im Jahr. Der Erlös geht zu hundert Prozent an einen guten Zweck.',
         text=['Auf der Kinderkleiderbörse gibt es gut erhaltene Kleidung, Spielzeug und alles rund ums Kind. Der Erlös aus Café und Standgebühren fließt immer zu hundert Prozent einem guten Zweck zu, zum Beispiel dem Haus Hannah, dem Kinderhospiz in Olpe oder Schulprojekten.'],
         wann='Je ein Sonntag im März und im September', wo='Schulzentrum, Bültstraße 2',
         kontakt='Britta Diesen, <a href="tel:+49255798888">02557 98888</a>'),
    dict(slug='kolping', name='Kolpingsfamilie Wettringen', kat='erwachsene',
         kurz='Gemeinschaft, Bildung und Engagement vor Ort.',
         satz='Gemeinschaft, Bildung und Engagement vor Ort, in der Tradition Adolph Kolpings.',
         text=['Die Kolpingsfamilie Wettringen steht für Gemeinschaft, Bildung und Engagement im Ort. Gemeinsam mit der Kirchengemeinde unterstützt sie unter anderem die <a href="/gruppen/kalembe/">Mädchenschule in Kalembe</a>.',
               'Programm und Termine stehen auf der Seite der Kolpingsfamilie.'],
         web=('Seite der Kolpingsfamilie', 'https://vor-ort.kolping.de/kolpingsfamilie-wettringen/')),
    dict(slug='frauentreff', name='Internationaler Frauentreff', kat='erwachsene',
         kurz='Seit 2014 treffen sich Frauen aller Nationen und Religionen, um sich kennenzulernen und gemeinsam etwas zu unternehmen.',
         satz='Frauen aller Nationen und Religionen lernen sich kennen und unternehmen etwas zusammen.',
         text=['Seit 2014 treffen sich im Pfarrzentrum Frauen aus vielen Ländern und Religionen. Sie lernen sich kennen, tauschen sich aus und unternehmen gemeinsam etwas. Neue Frauen sind jederzeit willkommen.'],
         wann='Dritter Montag im Monat, 20 Uhr', wo=PZ, kontakt='Britta Diesen, <a href="tel:+49255798888">02557 98888</a>',
         bild=('frauentreff', 'Gruppenbild des Internationalen Frauentreffs im Pfarrzentrum', 600, 400)),
    dict(slug='buecherei', name='Bücherei KÖB St. Petronilla', kat='erwachsene kinder',
         kurz='Einige tausend Bücher, Hörbücher, Spiele und DVDs, betreut von 17 Ehrenamtlichen.',
         satz='Bücher, Hörbücher, Spiele, Zeitschriften und DVDs für alle Altersgruppen, mitten im Pfarrzentrum.',
         text=['Der Bestand umfasst einige tausend Medien: Bücher für Kinder, Jugendliche und Erwachsene, Kinder-CDs, Hörbücher, Spiele, Zeitschriften und DVDs. Siebzehn Ehrenamtliche betreuen die Bücherei.',
               'Für Dreijährige gibt es kostenlos das Lesestart-Set mit Bilderbuch und Vorlesetipps, auch ohne Leserausweis. Wer das Team verstärken möchte, spricht die Mitarbeiterinnen gern an.'],
         wann='Sonntag 10 bis 12 Uhr<br>Mittwoch 15 bis 18 Uhr<br>Donnerstag 17 bis 19 Uhr', wo=PZ,
         kontakt='<a href="tel:+4925574169500">02557 4169500</a> (während der Öffnungszeiten)<br><a href="mailto:buecherei-wettringen@bistum-muenster.de">buecherei-wettringen@bistum-muenster.de</a>',
         insta='buecherei_wettringen', fb='https://www.facebook.com/buechereiwettringen/'),
    dict(slug='choere', name='Chöre und Singgruppen', kat='musik kinder',
         kurz='Petronillachor, Projekt-Chor, Singschar und die Michaelspatzen in Bilk.',
         satz='Vier Chöre für Kinder und Erwachsene. Wer Freude am Singen hat, kommt einfach zur Probe.',
         text=['<div class="choere"><div><h2>Petronillachor</h2><p>Der Kirchenchor der Pfarrkirche.</p><p class="choere__wann">Dienstags 19:30 Uhr, Pfarrzentrum</p></div>'
               '<div><h2>Projekt-Chor</h2><p>Singt zu besonderen Gottesdiensten, zuletzt zur Firmung der Kinder der Elisabeth-Schule in St. Michael. Interessierte sind herzlich eingeladen.</p><p class="choere__wann">Mittwochs 19:30 Uhr, Pfarrzentrum</p></div>'
               '<div><h2>Singschar</h2><p>Für alle Kinder im Grundschulalter, die Freude am Singen haben. Sie sind jederzeit willkommen.</p><p class="choere__wann">Dienstags 17 bis 18 Uhr, Pfarrzentrum</p></div>'
               '<div><h2>Michaelspatzen</h2><p>Der Kinderchor in Bilk.</p><p class="choere__wann">Dienstags 17 bis 17:45 Uhr, Bücherei St. Michael im Franz-von-Assisi-Haus</p></div></div>'],
         kontakt='Über das Pfarrbüro, ' + TEL),
    dict(slug='elisabeth-konferenz', name='Caritas Elisabeth-Konferenz', kat='senioren',
         kurz='Seniorenarbeit, Begleitung ausländischer Familien, Verbindung zum Elisabethstift und zum Marienheim.',
         satz='Ehrenamtliche Caritas in der Gemeinde: für Ältere, für Familien und für alle, die Hilfe brauchen.',
         text=['Die Elisabeth-Konferenz ist die ehrenamtliche Caritas der Gemeinde. Sie kümmert sich um Seniorinnen und Senioren, begleitet ausländische Familien, hält die Verbindung zum Caritas-Elisabethstift und zum Marienheim und organisiert die Kleidersammlung.'],
         kontakt='Anna Mieves, <a href="tel:+4925571083">02557 1083</a>'),
    dict(slug='seniorenstuebchen', name='Seniorenstübchen und Doppelkopf', kat='senioren',
         kurz='Kaffee trinken, spielen und beisammen sein.',
         satz='Jeden Montag Kaffee trinken, Karten spielen und beisammen sein.',
         text=['Jeden Montag treffen sich Seniorinnen und Senioren im Pfarrzentrum zum Kaffeetrinken, zum Doppelkopf und zum Erzählen. Wer dazukommen möchte, ist herzlich eingeladen.'],
         wann='Montags 15 Uhr', wo=PZ, kontakt='Über das Pfarrbüro, ' + TEL),
    dict(slug='seniorengemeinschaft-bilk', name='Seniorengemeinschaft Bilk', kat='senioren',
         kurz='Treffen mit wechselndem Programm im Franz-von-Assisi-Haus.',
         satz='Einmal im Monat Treffen in Bilk, jedes Mal mit anderem Programm.',
         text=['Die Seniorengemeinschaft Bilk trifft sich jeden ersten Mittwoch im Monat im Franz-von-Assisi-Haus, jeweils mit wechselndem Programm.'],
         wann='Erster Mittwoch im Monat', wo=FVA, kontakt='Annemarie Hüwe, <a href="tel:+4925571079">02557 1079</a>'),
    dict(slug='trauerbesuchskreis', name='Trauerbesuchskreis', kat='senioren',
         kurz='Etwa sechs Wochen nach einem Trauerfall bietet der Kreis den Angehörigen einen Besuch an.',
         satz='Ein Gruß der Gemeinde in schweren Tagen.',
         text=['Der Trauerbesuchskreis besteht aus mehreren Gemeindemitgliedern. Etwa sechs Wochen nach einem Trauerfall bieten sie den Angehörigen einen Besuch an. Dabei überreichen sie einen kleinen Bronzeengel als Gruß der Kirchengemeinde.',
               'Eine regelmäßige professionelle Trauerbegleitung bietet der Kreis nicht an, er kann aber bei Bedarf auf Hilfsangebote hinweisen.'],
         schluss=('Einen Besuch wünschen?', 'Melden Sie sich im Pfarrbüro, der Trauerbesuchskreis kommt gern zu Ihnen.'),
         kontakt='Gisela Fernströning, <a href="tel:+4925571888">02557 1888</a><br>Ingrid Lohaus, <a href="tel:+4925571852">02557 1852</a>'),
    dict(slug='taufbegleitkreis', name='Taufbegleitkreis', kat='kinder',
         kurz='Begleitet Tauffamilien und pflanzt jedes Jahr einen Taufbaum für die Täuflinge.',
         satz='Begleitet Familien rund um die Taufe, mit dem Taufbaum als schöner Erinnerung.',
         text=['Jedes Jahr pflanzt der Taufbegleitkreis einen Obstbaum zwischen der Kita St. Martin und dem Pastorat am Haverkamp. Eingeladen sind alle Kinder, die im Vorjahr getauft wurden, mit ihren Eltern. Der Baum wird gesegnet und bekommt eine Plakette, die Kinder dürfen ihn besuchen, gießen und das Obst ernten.',
               'Danach lädt der Kreis die Familien zu Kaffee und Kuchen ins Pfarrzentrum ein. Alles zur Taufe selbst steht auf der Seite <a href="/sakramente/taufe/">Taufe</a>.'],
         kontakt='Über das Pfarrbüro, ' + TEL),
    dict(slug='st-kizito', schluss=('Helfen Sie mit', 'Jede Spende kommt an. Fragen beantworten wir Ihnen gern.'), name='Partnergemeinde St. Kizito, Ghana', kat='welt',
         kurz='Der Ghanakreis unterstützt Schulen, Kindergärten und Brunnen in Kpandai und den Außengemeinden.',
         satz='Seit vielen Jahren verbunden mit der Gemeinde St. Kizito in Kpandai im Norden Ghanas.',
         text=['Der Ghanakreis St. Kizito hält die Partnerschaft mit der Gemeinde in Kpandai lebendig. Mit Spenden aus Wettringen und Hilfe des Landes NRW wurden in den Außengemeinden ein Kindergarten und Grundschulen gebaut, in Nawuri und Baduri neue Brunnen gebohrt. Zuletzt konnten Spielgeräte für den Kindergarten in Wiae und die Grundschulen in Buya und Balai angeschafft werden.',
               '<h2>Spenden</h2><p>Wer die Projekte unterstützen möchte, spendet an die Bistumskasse Münster, IBAN DE29 4006 0265 0002 0001 00, Verwendungszweck: 8.9430.39270/UK48 Projekt St. Kizito/Ghana. Für eine Spendenquittung bitte Name und Adresse im Verwendungszweck angeben.</p>'],
         kontakt='Über das Pfarrbüro, ' + TEL),
    dict(slug='kalembe', schluss=('Helfen Sie mit', 'Jede Spende kommt an. Fragen beantworten wir Ihnen gern.'), name='Mädchenschule Kalembe, Kongo', kat='welt',
         kurz='Grund- und Berufsschule für Mädchen und junge Mütter, getragen von Spenden aus Wettringen.',
         satz='Eine Schule für Mädchen und junge Mütter in der Demokratischen Republik Kongo, getragen aus Wettringen.',
         text=['In Kalembe, einem kleinen Dorf in der Demokratischen Republik Kongo, wurde 2016 eine Grund- und Berufsschule für Mädchen und junge Frauen eröffnet: die „École St. Petronilla de Dubie“.',
               'Möglich wurde sie durch die Kirchengemeinde, die Kolpingsfamilie und viele Spenderinnen und Spender aus Wettringen. Im Kongo gehen viele Mädchen nicht zur Schule und bekommen sehr jung selbst Kinder. Bildung verändert hier ein ganzes Leben. Dafür setzt sich der Förderverein Mädchenschule St. Petronilla in Kalembe ein.'],
         kontakt='Förderverein, <a href="tel:+4925577077">02557 7077</a><br><a href="mailto:Maedchenschule-Kalembe@gmx.de">Maedchenschule-Kalembe@gmx.de</a>',
         web=('kalembe.de', 'https://www.kalembe.de/')),
    dict(slug='indien', schluss=('Pate werden', 'Eine Patenschaft schenkt einem Mädchen in Indien den Schulbesuch. Pfarrer Ravi erzählt Ihnen gern mehr.'), name='Indien-Schulprojekt', kat='welt',
         kurz='Patenschaften für Mädchen und Hilfe für Schulen in der Heimat von Pfarrer Ravi.',
         satz='Patenschaften für Mädchen und Hilfe für Schulen in der Heimat von Pfarrer Ravi.',
         text=['Pfarrer Ravi betreut ein Schulprojekt in seiner Heimat in Indien. Rund 70 Mädchen haben Patinnen und Paten aus Wettringen, Neuenkirchen, Rheine und Heiden. Bei seinem letzten Besuch konnte er fast allen die Briefe persönlich übergeben.',
               'Jede Spende kommt zu hundert Prozent an. Wer eine Patenschaft übernehmen möchte, meldet sich direkt bei Pfarrer Ravi.'],
         kontakt='Pfarrer Ravi, <a href="tel:+4915738318663">01573 8318663</a>',
         bild=('indien-bibliothek', 'Pfarrer Ravi mit Lehrkräften und Kindern in der Schulbibliothek in Indien', 900, 1599)),
]


def gruppen_karte(g):
    kats = g['kat'].split()
    farbe = KAT[kats[0]][1]
    return ('<a class="gruppe gruppe--%s" data-kat="%s" href="/gruppen/%s/"><h3>%s</h3><p>%s</p>%s<span class="gruppe__mehr">Zur Seite<svg aria-hidden="true"><use href="#i-pfeil"/></svg></span></a>'
            % (farbe, g['kat'], g['slug'], e(g['name']), e(g['kurz']),
               '<span class="gruppe__insta"><svg aria-hidden="true"><use href="#i-insta"/></svg>Instagram</span>' if g.get('insta') else ''))


def gruppen_seite(g):
    kats = g['kat'].split()
    knoepfe = ''
    if g.get('insta'):
        knoepfe += knopf('Auf Instagram: @' + g['insta'], 'https://www.instagram.com/%s/' % g['insta'], 'i-insta', 'knopf--insta')
    if g.get('web'):
        knoepfe += knopf(g['web'][0], g['web'][1], 'i-web', 'knopf--hell')
    seiten = ''
    if g.get('bild'):
        n, a, b, h = g['bild']
        seiten = '<figure class="seite__bild">%s</figure>' % bild(n, a, b, h)
    links = []
    if g.get('insta'):
        links.append('<a href="https://www.instagram.com/%s/" rel="noopener">Instagram</a>' % g['insta'])
    if g.get('fb'):
        links.append('<a href="%s" rel="noopener">Facebook</a>' % g['fb'])
    if g.get('web'):
        links.append('<a href="%s" rel="noopener">%s</a>' % (g['web'][1], e(g['web'][0])))
    insta_kasten = ''
    if g.get('insta'):
        insta_kasten = ('<div class="insta"><svg aria-hidden="true"><use href="#i-insta"/></svg><div><h2>Aktuelles auf Instagram</h2>'
                        '<p>Fotos, Termine und Neuigkeiten der Gruppe gibt es auf Instagram.</p>'
                        '<a class="textlink" href="https://www.instagram.com/%s/" rel="noopener">@%s öffnen<svg aria-hidden="true"><use href="#i-pfeil"/></svg></a></div></div>') % (g['insta'], g['insta'])
    andere = [x for x in GRUPPEN if x is not g and set(x['kat'].split()) & set(kats)][:6]
    inhalt = kopf(g['name'], e(g['satz']), KAT[kats[0]][1], ('/gruppen/', 'Gruppen und Verbände'), knoepfe)
    inhalt += '''
<div class="innen seite">
  <div class="seite__haupt">%s%s</div>
  <aside class="seite__rand">%s%s</aside>
</div>
<section class="innen weitere"><h2>Mehr aus %s</h2><div class="gruppen__raster">%s</div></section>
''' % (textseite(g['text']), insta_kasten, seiten,
       fakten([('Wann', g.get('wann', '')), ('Wo', g.get('wo', '')), ('Kontakt', g.get('kontakt', '')), ('Im Netz', ' · '.join(links))]),
       e(KAT[kats[0]][0]), ''.join(gruppen_karte(x) for x in andere))
    wort, satz = g.get('schluss', ('Lust mitzumachen?', 'Kommen Sie einfach vorbei oder melden Sie sich. Neue Gesichter sind immer willkommen.'))
    if g.get('insta'):
        ziel = ('Zu Instagram', 'https://www.instagram.com/%s/' % g['insta'])
    elif g.get('web'):
        ziel = ('Zu ' + g['web'][0], g['web'][1])
    else:
        ziel = ('Pfarrbüro anrufen: 02557 1276', 'tel:+4925571276')
    inhalt += schluss(wort, satz, ziel[0], ziel[1])
    return inhalt


def gruppen_uebersicht():
    chips = '<li><button class="chip" type="button" data-kat="alle" aria-pressed="true">Alle</button></li>' + ''.join(
        '<li><button class="chip" type="button" data-kat="%s" aria-pressed="false">%s</button></li>' % (k, e(v[0])) for k, v in KAT.items())
    inhalt = kopf('Gruppen und Verbände', 'Vom Kinderchor bis zum Seniorenstübchen: In St. Petronilla ist für jede und jeden etwas dabei.', 'rot')
    inhalt += '''
<section class="abschnitt abschnitt--eng">
  <div class="innen">
    <div class="bildreihe">
      <figure>%s<figcaption>Kinderkleiderbörse der kfd</figcaption></figure>
      <figure>%s<figcaption>Kita St. Martin</figcaption></figure>
      <figure>%s<figcaption>Internationaler Frauentreff</figcaption></figure>
    </div>
    <ul class="chips" aria-label="Gruppen filtern" id="gruppen-filter">%s</ul>
    <div class="gruppen__raster" id="gruppen-liste">%s</div>
    <h2 class="zwischen" id="welt">Einrichtungen der Gemeinde</h2>
    <div class="gruppen__raster">
      <a class="gruppe gruppe--blau" href="/kitas/"><h3>Kitas und Familienzentrum</h3><p>Kita St. Martin und Kita St. Monika, seit 2009 gemeinsam Familienzentrum NRW.</p><span class="gruppe__mehr">Zur Seite<svg aria-hidden="true"><use href="#i-pfeil"/></svg></span></a>
      <a class="gruppe gruppe--grau" href="https://www.marienheim-wettringen.de" rel="noopener"><h3>Marienheim Wettringen</h3><p>Wohnen, Tagesförderstätte und Begleitung für Menschen mit Behinderung, Unter den Linden 12.</p><span class="gruppe__mehr">marienheim-wettringen.de<svg aria-hidden="true"><use href="#i-pfeil"/></svg></span></a>
      <div class="gruppe gruppe--grau"><h3>Caritas-Elisabethstift</h3><p>Pflege, Tagespflege, Betreutes Wohnen, Mittagstisch und Beratung, Gnoiener Platz 4–8.</p><p class="gruppe__wann"><a href="tel:+49255793630">02557 93630</a></p></div>
    </div>
  </div>
</section>''' % (bild('kleiderboerse', 'Viele Besucher an Ständen mit Kinderkleidung auf dem Schulhof', 1400, 969),
                 bild('kita-martin', 'Kita St. Martin mit Spielgelände im Herbst', 724, 484),
                 bild('frauentreff', 'Gruppenbild des Internationalen Frauentreffs im Pfarrzentrum', 600, 400),
                 chips, ''.join(gruppen_karte(g) for g in GRUPPEN))
    inhalt += schluss('Die passende Gruppe gesucht?', 'Das Pfarrbüro hilft Ihnen gern weiter und stellt den Kontakt her.', 'Pfarrbüro anrufen: 02557 1276', 'tel:+4925571276')
    return inhalt


# ---------------------------------------------------------------- weitere Seiten
SEITEN = {}

SEITEN['livestream/index.html'] = ('Livestream', 'Die Sonntagsmesse aus St. Petronilla live auf YouTube.', kopf(
    'Livestream', 'Jeden Sonntag um 11 Uhr übertragen wir die heilige Messe live aus der Pfarrkirche St. Petronilla. Die Übertragung beginnt etwa fünf Minuten vorher.', 'blau',
    knoepfe=knopf('Zum Livestream', LIVE, 'i-play', 'knopf--rot') + knopf('Alle Mitschnitte auf YouTube', 'https://www.youtube.com/@st.petronillawettringen2017/streams', 'i-web', 'knopf--hell')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <p>Der Knopf „Zum Livestream“ führt immer direkt zur laufenden Übertragung. Läuft gerade keine Übertragung, landen Sie auf dem YouTube-Kanal der Gemeinde mit allen Aufzeichnungen.</p>
    <p>Am Tag vor einer Übertragung erscheint oben auf jeder Seite ein Hinweis mit dem Gottesdienst und der Uhrzeit. Er verschwindet eine Stunde nach dem Ende der Messe.</p>
    <h2>So sehen Sie zu</h2>
    <ul class="liste"><li>Am Computer, Tablet oder Handy auf „Zum Livestream“ tippen. Ein YouTube-Konto brauchen Sie nicht.</li><li>Auf dem Fernseher: in der YouTube-App nach „St. Petronilla Wettringen“ suchen.</li><li>Kommt kein Bild, kurz warten und die Seite neu laden. Die Übertragung startet etwa fünf Minuten vor Beginn.</li></ul>
  </div>
  <aside class="seite__rand">''' + fakten([('Wann', 'Sonntags 11 Uhr'), ('Wo', 'Pfarrkirche St. Petronilla'), ('Fragen', 'Pfarrbüro, ' + TEL)]) + '''</aside>
</div>''' + schluss('Lieber vor Ort?', 'Alle Gottesdienste in St. Petronilla, St. Michael, im Marienheim und im Elisabethstift stehen im Gottesdienstplan.', 'Zum Gottesdienstplan', '/#gottesdienste', 'kirche-sued', 'Die Pfarrkirche St. Petronilla aus Sandstein mit rotem Ziegeldach und grünem Kupferturm vor blauem Himmel', 768, 1024))

KARTEN_SAKRAMENTE = [
    ('taufe', 'i-taufe', 'Taufe', 'Wir taufen einzeln und in gemeinsamen Tauffeiern für mehrere Kinder.', '/sakramente/taufe/', 'Alles zur Taufe'),
    ('erstkommunion', 'i-hostie', 'Erstkommunion', 'Erstkommunion 2027: Sonntag, 2. Mai, und Christi Himmelfahrt, 6. Mai, in St. Petronilla.', '/sakramente/erstkommunion/', 'Alles zur Erstkommunion'),
    ('firmung', 'i-firmung', 'Firmung', 'Eingeladen sind Jugendliche, die nach den Sommerferien die 10. Klasse besuchen.', '/sakramente/firmung/', 'Alles zur Firmung'),
    ('hochzeit', 'i-ringe', 'Hochzeit', 'Sie möchten in St. Petronilla oder St. Michael heiraten? Melden Sie sich früh, dann klären wir Termin und Vorbereitung.', '/ansprechpartner/?anliegen=Hochzeit#nachricht', 'Hochzeit anfragen'),
    ('krankheit', 'i-haus', 'Krankheit und Alter', 'Am ersten Freitag im Monat bringen wir Kranken und Älteren die Kommunion nach Hause. Auch die Krankensalbung ist jederzeit möglich.', '/ansprechpartner/?anliegen=Krankenkommunion#nachricht', 'Besuch wünschen'),
    ('trauer', 'i-kerze', 'Trauerfall', 'Wir begleiten Sie. Rufen Sie im Pfarrbüro an, wir besprechen Beerdigung und Gottesdienst mit Ihnen. Ordnung und Gebühren des Friedhofs finden Sie unter <a href="/downloads/">Downloads</a>.', '/ansprechpartner/?anliegen=Trauerfall#nachricht', 'Pfarrbüro schreiben'),
]
SEITEN['sakramente/index.html'] = ('Sakramente', 'Taufe, Erstkommunion, Firmung, Hochzeit, Krankheit und Trauerfall in St. Petronilla Wettringen.', kopf(
    'Sakramente', 'Taufe, Erstkommunion, Firmung, Hochzeit, Krankheit und Abschied: Wir begleiten Sie an den wichtigen Stationen des Lebens.', 'rot') + '''
<section class="abschnitt abschnitt--eng"><div class="innen"><div class="anliegen">''' + ''.join(
    '<div class="anliegen__karte" id="%s"><h3><svg aria-hidden="true"><use href="#%s"/></svg>%s</h3><p>%s</p><a class="knopf knopf--hell" href="%s">%s</a></div>' % k
    for k in KARTEN_SAKRAMENTE) + '</div></div></section>' + schluss(
    'Lieber persönlich?', 'Das Pfarrbüro ist montags und mittwochs von 9 bis 12 Uhr und donnerstags von 15 bis 17 Uhr für Sie da.', 'Pfarrbüro anrufen: 02557 1276', 'tel:+4925571276', 'kirche-turm', 'Turm der Pfarrkirche mit der Figur der heiligen Petronilla über dem Portal', 1100, 1589))

SEITEN['sakramente/taufe/index.html'] = ('Taufe', 'Taufe in St. Petronilla Wettringen: Einzeltaufe und gemeinsame Tauffeier.', kopf(
    'Taufe', 'In der Taufe sagt Gott jedem Menschen zu: Du bist mein geliebtes Kind. Zugleich ist sie die Aufnahme in unsere Gemeinde und in die weltweite Kirche.', 'blau', ('/sakramente/', 'Sakramente'),
    knopf('Taufe anfragen', '/ansprechpartner/?anliegen=Taufe#nachricht', 'i-mail', 'knopf--rot')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <p>Wir taufen Kinder, Jugendliche und Erwachsene. Neben der Einzeltaufe gibt es regelmäßig gemeinsame Tauffeiern für mehrere Kinder mit ihren Familien, Patinnen und Paten. So feiern Sie im Kreis anderer Familien, und die Gemeinschaft der Gemeinde wird spürbar.</p>
    <h2>So kommen Sie zur Taufe</h2>
    <ol class="schritte"><li><strong>Melden Sie sich im Pfarrbüro</strong>, telefonisch oder über das Formular. Dort erfahren Sie die nächsten Tauftermine.</li><li><strong>Taufgespräch:</strong> Ein Seelsorger bespricht mit Ihnen die Feier und alles, was Sie mitbringen.</li><li><strong>Tauffeier</strong> in St. Petronilla oder St. Michael, einzeln oder gemeinsam mit anderen Familien.</li></ol>
    <p>Nach der Taufe lädt der <a href="/gruppen/taufbegleitkreis/">Taufbegleitkreis</a> alle Familien ein, gemeinsam einen Taufbaum zu pflanzen.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Anmeldung', 'Pfarrbüro, ' + TEL), ('Bürozeiten', 'Mo und Mi 9 bis 12 Uhr<br>Do 15 bis 17 Uhr'), ('Wo', 'Pfarrkirche St. Petronilla oder St. Michael, Bilk')]) + '''</aside>
</div>''' + schluss('Ihr Kind soll getauft werden?', 'Schreiben Sie uns kurz, wir melden uns mit den nächsten Terminen.', 'Taufe anfragen', '/ansprechpartner/?anliegen=Taufe#nachricht', 'kirche-sued', 'Die Pfarrkirche St. Petronilla aus Sandstein mit rotem Ziegeldach und grünem Kupferturm vor blauem Himmel', 768, 1024))

SEITEN['sakramente/erstkommunion/index.html'] = ('Erstkommunion', 'Erstkommunion 2027 in St. Petronilla Wettringen.', kopf(
    'Erstkommunion', 'Die Erstkommunion 2027 feiern wir am Sonntag, 2. Mai, und an Christi Himmelfahrt, 6. Mai, in der Pfarrkirche St. Petronilla.', 'rot', ('/sakramente/', 'Sakramente')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <p>Die Vorbereitung auf die Erstkommunion ist für die Kinder und für ihre Eltern. Die Einladungen für 2027 sind verschickt, die Anmeldung ist abgeschlossen. Den Elternabend gab es am 25. November im Pfarrzentrum.</p>
    <p>Sie sind neu zugezogen oder haben keine Einladung bekommen? Melden Sie sich im Pfarrbüro.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Termine 2027', 'Sonntag, 2. Mai<br>Donnerstag, 6. Mai (Christi Himmelfahrt)'), ('Wo', 'Pfarrkirche St. Petronilla'), ('Fragen', 'Pfarrbüro, ' + TEL)]) + '''</aside>
</div>''' + schluss('Fragen zur Erstkommunion?', 'Das Pfarrbüro hilft weiter.', 'Frage stellen', '/ansprechpartner/?anliegen=Erstkommunion#nachricht', 'kirche-turm', 'Turm der Pfarrkirche mit der Figur der heiligen Petronilla über dem Portal', 1100, 1589))

SEITEN['sakramente/firmung/index.html'] = ('Firmung', 'Firmung in St. Petronilla Wettringen.', kopf(
    'Firmung', 'Zur Vorbereitung auf die Firmung sind alle Jugendlichen eingeladen, die nach den Sommerferien die 10. Klasse besuchen.', 'blau', ('/sakramente/', 'Sakramente')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <p>Die letzte Firmung haben wir am Sonntag, 22. November 2026, in der Pfarrkirche St. Petronilla gefeiert. Wann die Vorbereitung auf die nächste Firmung beginnt, erfahren Sie im Pfarrbüro.</p>
    <p>Für Jugendliche ab 15 gibt es außerdem jeden Monat eine Aktion von <a href="/gruppen/weiter/">#weiter</a>.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Ansprechpartner', 'Pfarrer Bernhard Schmedes, ' + TEL), ('Wer', 'Jugendliche ab der 10. Klasse')]) + '''</aside>
</div>''' + schluss('Fragen zur Firmung?', 'Pfarrer Schmedes und das Pfarrbüro helfen weiter.', 'Frage stellen', '/ansprechpartner/?anliegen=Firmung#nachricht'))

SEITEN['kitas/index.html'] = ('Kitas und Familienzentrum', 'Kita St. Martin, Kita St. Monika und Familienzentrum St. Petronilla in Wettringen.', kopf(
    'Kitas und Familienzentrum', 'Die Kirchengemeinde ist Träger der Kindertageseinrichtungen St. Martin und St. Monika im Herzen Wettringens. Seit 2009 sind beide gemeinsam zertifiziertes Familienzentrum NRW.', 'blau',
    knoepfe=knopf('Freie Plätze im Elternportal STEP', 'https://step.kreis-steinfurt.de/de/', 'i-web', 'knopf--rot')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <div class="kitas">
      <div class="kita"><figure>''' + bild('kita-martin', 'Kita St. Martin mit Spielgelände im Herbst', 724, 484) + '''</figure><h2>Kita St. Martin</h2><p>Vier Gruppen mit rund 80 Kindern von 0 bis 6 Jahren. Das 20-köpfige Team begleitet und fördert die Kinder jeden Tag, die Kita ist „Haus der kleinen Forscher“.</p>''' + fakten([('Adresse', 'Haverkamp 1a'), ('Leitung', 'Karin Raue'), ('Telefon', '<a href="tel:+4925571551">02557 1551</a>')]) + '''</div>
      <div class="kita"><figure>''' + bild('kita-monika', 'Kita St. Monika von außen', 724, 484) + '''</figure><h2>Kita St. Monika</h2><p>Ein 23-köpfiges Team arbeitet im offenen Konzept, mit Achtung und Wertschätzung, stärken- und bildungsorientiert. Die Kita ist „plusKITA“ und „Literatur-Kita NRW“.</p>''' + fakten([('Adresse', 'Frankostraße 6'), ('Leitung', 'Andrea Laurenz'), ('Telefon', '<a href="tel:+4925579299330">02557 9299330</a>')]) + '''</div>
    </div>
    <h2>Familienzentrum St. Petronilla</h2>
    <p>Über die Kitas hinaus bietet das Familienzentrum Angebote für Familien und alle Wettringerinnen und Wettringer, gleich welcher Herkunft, Konfession oder welchen Alters. Vieles, wofür man sonst nach Steinfurt oder Rheine fahren müsste, gibt es hier vor Ort.</p>
    <ul class="liste">
      <li><strong>Beratung:</strong> offene Sprechstunden der Erziehungsberatung, der Frühförderung und der Ehe-, Familien- und Lebensberatung, Therapie und Sprachförderung im Haus</li>
      <li><strong>Für Eltern:</strong> Elterncafé, Kurse zur Erziehung, Angebote für Väter mit ihren Kindern, Hospitation in der Kita</li>
      <li><strong>Tagespflege:</strong> Beratung, Vermittlung von Tagespflegeeltern und Kurse für sie</li>
      <li><strong>Familie und Beruf:</strong> Betreuung über die Öffnungszeiten hinaus, abwechselnde Schließtage beider Kitas, Notfallbetreuung für Geschwisterkinder</li>
    </ul>
    <p>Öffnungszeiten, Buchungszeiten und freie Plätze stehen aktuell im Elternportal STEP des Kreises Steinfurt.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Geöffnet', '7 bis 17 Uhr'), ('Träger', 'Katholische Kirchengemeinde St. Petronilla'), ('Elternportal', '<a href="https://step.kreis-steinfurt.de/de/" rel="noopener">step.kreis-steinfurt.de</a>')]) + '''</aside>
</div>''' + schluss('Einen Platz anfragen?', 'Melden Sie sich direkt bei der Kita oder schauen Sie im Elternportal STEP nach freien Plätzen.', 'Zum Elternportal STEP', 'https://step.kreis-steinfurt.de/de/', 'kita-martin', 'Kita St. Martin mit Spielgelände im Herbst', 724, 484))

RAUM = fakten([('Räume anfragen', 'Hausmeisterin Zahra Miabadi, <a href="tel:+4925574169668">02557 4169668</a>'), ('Pfarrbüro', TEL)])
SEITEN['pfarrzentren/pfarrzentrum-st-petronilla/index.html'] = ('Pfarrzentrum St. Petronilla', 'Pfarrzentrum St. Petronilla, Werninghoker Straße 1 in Wettringen: Bücherei, Juzi, Gruppen und Räume.', kopf(
    'Pfarrzentrum St. Petronilla', 'Mitten im Ort an der Werninghoker Straße 1: Hier sind Bücherei und Juzi zu Hause, hier proben die Chöre und treffen sich viele Gruppen.', 'rot',
    knoepfe=knopf('Auf der Karte zeigen', 'https://www.google.com/maps/search/?api=1&query=Werninghoker+Stra%C3%9Fe+1+Wettringen', 'i-ort', 'knopf--hell')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <h2>Was hier los ist</h2>
    <ul class="woche">
      <li><span>Sonntag</span><a href="/gruppen/buecherei/">Bücherei</a> 10 bis 12 Uhr</li>
      <li><span>Montag</span><a href="/gruppen/seniorenstuebchen/">Seniorenstübchen und Doppelkopf</a> 15 Uhr · am dritten Montag <a href="/gruppen/frauentreff/">Internationaler Frauentreff</a> 20 Uhr</li>
      <li><span>Dienstag</span><a href="/gruppen/choere/">Singschar</a> 17 bis 18 Uhr · <a href="/gruppen/choere/">Petronillachor</a> 19:30 Uhr</li>
      <li><span>Mittwoch</span><a href="/gruppen/buecherei/">Bücherei</a> 15 bis 18 Uhr · <a href="/gruppen/choere/">Projekt-Chor</a> 19:30 Uhr</li>
      <li><span>Donnerstag</span><a href="/gruppen/buecherei/">Bücherei</a> 17 bis 19 Uhr</li>
    </ul>
    <p>Im Untergeschoss liegt das <a href="/gruppen/juzi/">Jugendzentrum Juzi</a>. Außerdem finden hier Elternabende, Versammlungen und Feiern der Gemeinde statt.</p>
    <h2>Raum anfragen</h2>
    <p>Wer einen Raum im Pfarrzentrum nutzen möchte, spricht das mit der Hausmeisterin ab.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Adresse', 'Werninghoker Straße 1<br>48493 Wettringen')]) + RAUM + '''</aside>
</div>''' + schluss('Raum gesucht?', 'Fragen Sie bei der Hausmeisterin oder im Pfarrbüro nach freien Terminen.', 'Raum anfragen', '/ansprechpartner/?anliegen=Raum%20im%20Pfarrzentrum#nachricht', 'ort', 'Die Pfarrkirche St. Petronilla im Ortsbild von Wettringen', 768, 1024))

SEITEN['pfarrzentren/franz-von-assisi-haus/index.html'] = ('Franz-von-Assisi-Haus', 'Franz-von-Assisi-Haus in Bilk mit Bücherei St. Michael.', kopf(
    'Franz-von-Assisi-Haus', 'Der Treffpunkt der Gemeinde in Bilk, mit der Bücherei St. Michael.', 'blau',
    knoepfe=knopf('Auf der Karte zeigen', 'https://www.google.com/maps/search/?api=1&query=Franz-von-Assisi-Haus+Bilk+Wettringen', 'i-ort', 'knopf--hell')) + '''
<div class="innen seite">
  <div class="seite__haupt">
    <figure class="seite__bild seite__bild--breit">''' + bild('st-michael-bilk', 'Die Backsteinkirche St. Michael in Bilk mit hohem Glockenturm', 1600, 1086) + '''<figcaption>Die Kirche St. Michael in Bilk</figcaption></figure>
    <h2>Was hier los ist</h2>
    <ul class="woche">
      <li><span>Dienstag</span><a href="/gruppen/choere/">Michaelspatzen</a>, der Kinderchor, 17 bis 17:45 Uhr in der Bücherei St. Michael</li>
      <li><span>Mittwoch</span>am ersten Mittwoch im Monat <a href="/gruppen/seniorengemeinschaft-bilk/">Seniorengemeinschaft Bilk</a></li>
    </ul>
    <p>Gottesdienst in St. Michael ist sonntags um 9:30 Uhr und am ersten Mittwoch im Monat um 14:30 Uhr. Alle Zeiten stehen im <a href="/#gottesdienste">Gottesdienstplan</a>.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Ort', 'Bilk, 48493 Wettringen')]) + RAUM + '''</aside>
</div>''' + schluss('Bilk gehört dazu', 'Zwei Kirchen, eine Gemeinde: Termine aus Bilk und Wettringen stehen gemeinsam im Gottesdienstplan.', 'Zum Gottesdienstplan', '/#gottesdienste', 'st-michael-bilk', 'Die Backsteinkirche St. Michael in Bilk mit hohem Glockenturm', 1600, 1086))

DATEIEN = [
    ('Sternsinger 2027', [('Termin- und Checkliste 2027', '2027Termine.pdf'), ('Anmeldung und Einverständniserklärung', '2027Anmeldung.pdf'), ('Brief an die Eltern', '2027Eltern.pdf'), ('Segenstext für den Hausbesuch', '2027SegenstextHausbesuch.pdf')]),
    ('Friedhof', [('Friedhofsordnung', 'Friedhofsordnung-St.-Petronilla.pdf'), ('Gebührenordnung', 'Gebuehrenordnung-St.-Petronilla.pdf')]),
]


def dateien_html():
    out = ''
    for titel, liste in DATEIEN:
        out += '<h2>%s</h2><ul class="dateien">' % e(titel) + ''.join(
            '<li><a href="/downloads/%s"><svg aria-hidden="true"><use href="#i-datei"/></svg>%s<small>PDF, %d KB</small></a></li>'
            % (d, e(t), os.path.getsize(os.path.join(REPO, 'downloads', d)) // 1024) for t, d in liste) + '</ul>'
    return out


SEITEN['downloads/index.html'] = ('Downloads', 'Formulare, Pläne und Ordnungen der Kirchengemeinde St. Petronilla Wettringen.', kopf(
    'Downloads', 'Formulare, Pläne und Ordnungen der Gemeinde zum Ansehen und Ausdrucken.', 'grau') + '''
<div class="innen seite">
  <div class="seite__haupt">''' + dateien_html() + '''
    <h2>Messintentionen, Lektoren- und Messdienerpläne</h2>
    <p>Die aktuellen Pläne für Lektorinnen, Lektoren und Messdiener erhalten Sie im Pfarrbüro. Eine Messe für Verstorbene oder in einem besonderen Anliegen können Sie im Pfarrbüro bestellen, telefonisch oder über das <a href="/ansprechpartner/?anliegen=Messe%20für%20Verstorbene#nachricht">Formular</a>.</p>
  </div>
  <aside class="seite__rand">''' + fakten([('Fragen', 'Pfarrbüro, ' + TEL), ('Bürozeiten', 'Mo und Mi 9 bis 12 Uhr<br>Do 15 bis 17 Uhr')]) + '''</aside>
</div>''')

SEITEN['ansprechpartner/index.html'] = ('Ansprechpartner', 'Pfarrbüro, Seelsorger und Ansprechpartner der Kirchengemeinde St. Petronilla Wettringen.', kopf(
    'Ansprechpartner', 'Pfarrbüro, Seelsorger, Verwaltung und Räume: Hier finden Sie, wer Ihnen weiterhilft.', 'blau') + lies('ansprechpartner.html'))

SEITEN['impressum.html'] = ('Impressum', 'Impressum der Katholischen Kirchengemeinde St. Petronilla Wettringen.', kopf('Impressum', 'Angaben nach § 5 Digitale-Dienste-Gesetz (DDG) und § 18 Medienstaatsvertrag (MStV).', 'grau') + lies('impressum.html'))
SEITEN['datenschutz.html'] = ('Datenschutz', 'Datenschutzerklärung nach dem Gesetz über den Kirchlichen Datenschutz (KDG).', kopf('Datenschutz', 'Datenschutzerklärung nach dem Gesetz über den Kirchlichen Datenschutz (KDG).', 'grau') + lies('datenschutz.html'))
SEITEN['barrierefreiheit.html'] = ('Erklärung zur Barrierefreiheit', 'Wie barrierefrei diese Website ist und wie Sie uns Barrieren melden können.', kopf('Erklärung zur Barrierefreiheit', 'Wie barrierefrei diese Website ist und wie Sie uns Barrieren melden können.', 'grau') + lies('barrierefreiheit.html'))


def schreibe(pfad, text):
    ziel = os.path.join(REPO, pfad)
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    with open(ziel, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    start = lies('start.html').replace('%%GRUPPEN%%', ''.join(gruppen_karte(g) for g in GRUPPEN if g['slug'] in (
        'messdiener', 'sternsinger', 'juzi', 'kljb', 'pfadfinder', 'kfd', 'buecherei', 'choere', 'elisabeth-konferenz')))
    schreibe('index.html', seite('', 'Katholische Kirchengemeinde St. Petronilla in Wettringen und Bilk: Gottesdienste, Livestream, Gruppen und Ansprechpartner.', start, start=True))
    schreibe('gruppen/index.html', seite('Gruppen und Verbände', 'Alle Gruppen, Verbände und Einrichtungen der Kirchengemeinde St. Petronilla Wettringen.', gruppen_uebersicht()))
    for g in GRUPPEN:
        schreibe('gruppen/%s/index.html' % g['slug'], seite(g['name'], g['kurz'], gruppen_seite(g)))
    for pfad, (t, b, inhalt) in SEITEN.items():
        schreibe(pfad, seite(t, b, inhalt))
    print('gebaut:', 2 + len(GRUPPEN) + len(SEITEN), 'Seiten')


if __name__ == '__main__':
    main()
