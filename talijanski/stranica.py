#!/usr/bin/env python3
"""Iz hrvatske stranice (stranica/index.html) složi talijansku (stranica/it/index.html).
Svaka zamjena mora pronaći svoj tekst; ako se hrvatska stranica promijeni, skripta javlja što nije našla.
Pokreni: python3 talijanski/stranica.py"""
import re, sys, os
ROOT = os.path.join(os.path.dirname(__file__), '..', 'stranica')
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
t = src
DESC = ('Cruciverba classici gratis in italiano: tre livelli di difficoltà e tre misure, con parole di cultura generale '
        'e da uno a tre temi a scelta. Risolvili nel browser o stampali in A4.')

def rep(old, new, count=1):
    global t
    n = t.count(old)
    if n < 1:
        sys.exit(f'NON TROVATO: {old[:80]!r}')
    t = t.replace(old, new, count if count else n)

def resub(pat, new, flags=re.S):
    global t
    t2, n = re.subn(pat, new, t, count=1, flags=flags)
    if not n:
        sys.exit(f'NON TROVATO (regex): {pat[:80]!r}')
    t = t2

# ---------- head ----------
rep('<html lang="hr">', '<html lang="it">')
resub(r'<title>.*?</title>', '<title>Cruciverba – parole crociate gratis da risolvere e stampare</title>')
resub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">')
rep('<link rel="canonical" href="https://mojekrizaljke.eu/">', '<link rel="canonical" href="https://mojekrizaljke.eu/it/">')
rep('<meta property="og:site_name" content="Moje križaljke">', '<meta property="og:site_name" content="mojekrizaljke.eu">')
rep('<meta property="og:locale" content="hr_HR">', '<meta property="og:locale" content="it_IT">')
rep('<meta property="og:url" content="https://mojekrizaljke.eu/">', '<meta property="og:url" content="https://mojekrizaljke.eu/it/">')
resub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Cruciverba – parole crociate gratis">')
resub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">')
resub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="https://mojekrizaljke.eu/it/og.png?v=1">')
resub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="Cruciverba gratis su mojekrizaljke.eu">')
resub(r'<script type="application/ld\+json">.*?</script>',
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Cruciverba – mojekrizaljke.eu",'
      '"url":"https://mojekrizaljke.eu/it/","inLanguage":"it","description":"' + DESC + '"}</script>')
rep('href="favicon.svg"', 'href="../favicon.svg"')
rep('href="favicon.ico"', 'href="../favicon.ico"')
rep('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"')
rep('href="fontovi/', 'href="../fontovi/', 0)
# preusmjeravanje prema jeziku postoji samo na hrvatskoj (glavnoj) adresi
resub(r'<script id="jezik-auto">.*?</script>\n?', '')

# ---------- zaglavlje, odabir ----------
rep('<header><nav class="lang" aria-label="Jezik"><b>HR</b> · <a href="it/" hreflang="it" lang="it" data-j="it">IT</a></nav><h1>Križaljke</h1><p>Klasične križaljke s općim pojmovima i pojmovima iz jedne do tri odabrane teme. Više od 1700 križaljki za sve kombinacije težine, veličine i tema.</p></header>',
    '<header><nav class="lang" aria-label="Lingua"><a href="../" hreflang="hr" lang="hr" data-j="hr">HR</a> · <b>IT</b></nav><h1>Cruciverba</h1>'
    '<p>Cruciverba classici con parole di cultura generale e da uno a tre temi a scelta.</p></header>')
rep('<b>Težina</b>', '<b>Difficoltà</b>')
rep('<b>Veličina</b>', '<b>Misura</b>')
rep('<b>Teme (jedna do tri)</b>', '<b>Temi (da uno a tre)</b>')
rep('<b>Križaljka</b>', '<b>Cruciverba</b>')
rep('<h2 class="title" id="ttl">Učitavanje…</h2>', '<h2 class="title" id="ttl">Caricamento…</h2>')
rep('<div class="loading">Učitavanje križaljke…</div>', '<div class="loading">Caricamento del cruciverba…</div>', 0)
rep('aria-label="Prethodni pojam"', 'aria-label="Definizione precedente"', 0)
rep('aria-label="Sljedeći pojam"', 'aria-label="Definizione successiva"', 0)
rep('<button id="rs">Kreni ispočetka</button>', '<button id="rs">Ricomincia</button>')
rep('aria-controls="hbox">Provjeri</button>', 'aria-controls="hbox">Controlla</button>')
rep('aria-controls="pbox">Ispiši</button>', 'aria-controls="pbox">Stampa</button>')
rep('<button class="btn" id="rw">Otkrij riječ</button><button class="btn" id="ra">Otkrij sve</button>',
    '<button class="btn" id="rw">Rivela parola</button><button class="btn" id="ra">Rivela tutto</button>')
rep('Za Otkrij riječ odaberi polje s brojem riječi (vodoravno ili okomito).',
    'Per Rivela parola seleziona la casella con il numero della parola (orizzontale o verticale).', 0)
rep('Prvo odaberi polje s brojem riječi koju želiš otkriti.', 'Prima seleziona la casella con il numero della parola da rivelare.')
rep('S mojim upisanim slovima', 'Con le mie lettere')
rep('Ispiši (A4)', 'Stampa (A4)')
rep('<div class="stat">Popunjeno: <strong id="pf">0</strong> / <span id="pt">0</span> polja · Riješeno: <strong id="ps">0</strong> / <span id="pn">0</span> pojmova</div>',
    '<div class="stat">Caselle: <strong id="pf">0</strong> / <span id="pt">0</span> · Parole risolte: <strong id="ps">0</strong> / <span id="pn">0</span></div>')
rep('Bravo! Križaljka je točno riješena.', 'Bravo! Cruciverba risolto correttamente.')
rep('<h2>Vodoravno</h2>', '<h2>Orizzontali</h2>')
rep('<h2>Okomito</h2>', '<h2>Verticali</h2>')

# ---------- opis i podnožje ----------
resub(r'<section class="about">.*?</section>',
      '<section class="about">\n<h2>I cruciverba</h2>\n<p>Qui puoi risolvere gratis cruciverba classici in italiano, con lo schema fitto all\'americana. '
      'Ci sono tre livelli di difficoltà (Facile, Medio e Difficile) e tre misure (11 × 11, 13 × 13 e 15 × 15 caselle). '
      'Oltre alle parole di cultura generale puoi scegliere da uno a tre temi: cultura generale, cinema e TV, musica italiana, storia e arte, '
      'calcio e sport, cucina e vini, geografia d\'Italia. Come nei cruciverba italiani, nelle caselle le parole si scrivono senza accenti. '
      'Il cruciverba si risolve direttamente nel browser, su computer, tablet o cellulare, oppure si stampa su un foglio A4. '
      'Non serve registrarsi e non ci sono pubblicità. I progressi restano salvati nel tuo browser, così puoi continuare da dove eri rimasto.</p>\n</section>')
resub(r'<footer>.*?</footer>',
      '<footer><span class="ai">Questi cruciverba sono composti dall\'intelligenza artificiale. Cerchiamo di rendere le definizioni corrette, '
      'ma qualche errore può sfuggire. Se ne trovi uno, scrivici a <a href="mailto:kontakt@mojekrizaljke.eu">kontakt@mojekrizaljke.eu</a> e lo correggeremo. · '
      '<a href="privacy.html">Privacy</a></span></footer>')
rep('aria-label="Sakrij tipkovnicu">Sakrij</button>', 'aria-label="Nascondi tastiera">Nascondi</button>')
rep('aria-label="Unos slova"', 'aria-label="Inserimento lettere"')

# ---------- skripta ----------
resub(r'<script>/\* iz gen\.js:.*?</script>', '<script>/* parole italiane: ogni lettera occupa una casella */const KrizGen={tok(s){return [...s]}};</script>')
rep("const DIFF=[['opca','Lagana'],['teska','Srednja'],['strucna','Teška']];", "const DIFF=[['opca','Facile'],['teska','Medio'],['strucna','Difficile']];")
rep("const SIZE=[['mala','Mala','11 × 11'],['srednja','Srednja','13 × 13'],['velika','Velika','15 × 15']];", "const SIZE=[['mala','Piccolo','11 × 11'],['srednja','Medio','13 × 13'],['velika','Grande','15 × 15']];")
rep("const TH=[['o','Opća kultura'],['f','Filmska kultura'],['r','Rock&roll'],['p','Povijest'],['a','Astronomija'],['m','Automoto'],['k','Kozmetika']];",
    "const TH=[['o','Cultura generale'],['f','Cinema e TV'],['r','Musica italiana'],['p','Storia e arte'],['a','Calcio e sport'],['m','Cucina e vini'],['k','Geografia d\\'Italia']];")
rep("LS.get('kriz-odabir4')", "LS.get('it-odabir1')")
rep("LS.set('kriz-odabir4',sel)", "LS.set('it-odabir1',sel)")
rep('title="Dodano ${p.datum||\'\'}"', 'title="Aggiunto il ${p.datum||\'\'}"')
resub(r"const n=L\.length;\$\('vnote'\)\.textContent=n\?`\$\{n\} križaljk.*?`:'';", "const n=L.length;$('vnote').textContent=n?`${n} cruciverba per questa scelta`:'';")
rep("$('vnote').textContent='Najviše tri teme. Prvo isključi jednu od odabranih.'", "$('vnote').textContent='Al massimo tre temi. Prima deselezionane uno.'")
rep("$('ttl').textContent='Učitavanje…'", "$('ttl').textContent='Caricamento…'")
rep('Križaljku nije moguće učitati. Osvježi stranicu.', 'Impossibile caricare il cruciverba. Ricarica la pagina.')
rep('Za ovaj odabir još nema križaljki.', 'Per questa scelta non ci sono ancora cruciverba.')
rep('`Križaljka ${sel.v}<span>', '`Cruciverba ${sel.v}<span>')
rep("fetch('rijeseno.txt'", "fetch('risolto.txt'")
rep("const R=['Q W E R T Z U I O P Š Đ','A S D F G H J K L Č Ć Ž','Y X C V B N M LJ NJ DŽ'];", "const R=['Q W E R T Y U I O P','A S D F G H J K L','Z X C V B N M'];")
rep('aria-label="Obriši">⌫</button>', 'aria-label="Cancella">⌫</button>')
rep("function type(ch){ch=ch.toLocaleUpperCase('hr');if(!/^([A-ZČĆĐŠŽ]|LJ|NJ|DŽ)$/.test(ch))return;",
    "function type(ch){ch=ch.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toUpperCase();if(!/^[A-Z]$/.test(ch))return;")
rep("if(last&&(ch=='J'&&/^[LN]$/.test(val[last.r][last.c])||ch=='Ž'&&val[last.r][last.c]=='D')){val[last.r][last.c]+=ch;last=null;save();paint();return}\n", "")
rep("last=ch.length==1&&/[LND]/.test(ch)?{r:cur.r,c:cur.c}:null;", "last=null;")
rep("'Sigurno? Dodirni opet'", "'Sicuro? Tocca di nuovo'")
rep("const title='Križaljka '+sel.v", "const title='Cruciverba '+sel.v")
rep('KRIŽALJKE <i>·</i> mojekrizaljke.eu', 'CRUCIVERBA <i>·</i> mojekrizaljke.eu/it')
rep('· ${P.words.length} pojmova</div>', '· ${P.words.length} definizioni</div>')
rep('`<h3>Vodoravno</h3>', '`<h3>Orizzontali</h3>')
rep('<h3>Okomito</h3>', '<h3>Verticali</h3>')
# tastiera italiana: righe di 10, 9 e 7 tasti + cancella, centrate
rep('</style></head>', '.okb .kr{display:flex;justify-content:center}.okb .kr button{flex:0 0 calc((100% - 36px)/10)}.okb .kr button.w2{flex-basis:calc((100% - 36px)/10*1.6)}\n</style></head>')

# kontrola: ne smije ostati hrvatski tekst na stranici
left = [w for w in ['Križaljk', 'križaljk', 'Vodoravno', 'Okomito', 'Ispiši', 'Provjeri', 'Otkrij', 'pojmova', 'Učitavanje', 'Privatnost', 'tipkovnic', 'rijeseno']
        if w in re.sub(r'/\*.*?\*/|//[^\n]*', '', t, flags=re.S)]
if left:
    sys.exit('Ostao hrvatski tekst: ' + ', '.join(left))
os.makedirs(os.path.join(ROOT, 'it'), exist_ok=True)
open(os.path.join(ROOT, 'it', 'index.html'), 'w', encoding='utf-8').write(t)
print('stranica/it/index.html', len(t), 'znakova')
