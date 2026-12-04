"""Générateur de la maquette FL2T Menuiserie Agencement. Usage : python build.py <dossier-du-projet>
Contenus relevés le 04/12/2026 sur fl2t-agencement.fr (textes, logo, photos de chantiers), la fiche Obat (prestations, horaires,
certification) et Google (avis). Rien d'inventé. Visuels d'illustration du site actuel écartés."""
import os
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
A = 'assets/'
PH = A + 'ph/'
V = 3  # cache : incrémenter à chaque changement de CSS ou JS
TEL, TELH = '07 86 97 03 62', 'tel:0786970362'
ADR = ('3 allée des Cerisiers', '01990 Chaneins')
HOR = 'Lundi au vendredi, 7 h 30 – 16 h 30'

NAV = [('prestations.html', 'Prestations'), ('realisations.html', 'Réalisations')]


def pill(t, href, cls='', arrow='↗'):
    return f'<a class="pill {cls}" href="{href}"><span class="r"><span>{t}</span><span>{t}</span></span><b>{arrow}</b></a>'


def tile(src, cls='', style='', alt='', par=None, lazy=True):
    p = f' data-par="{par}" style="height:118%;width:100%"' if par else ''
    return f'<figure class="tile {cls}" style="{style}"><img src="{src}" alt="{alt}"{p}{" loading=lazy" if lazy else ""}></figure>'


def logo(cls=''):
    return f'<span class="lgo {cls}" aria-hidden="true"><i><img src="{A}logo.webp" alt=""></i><span><span class="wm"><b>FL2T</b> Agencement</span><small>Menuiserie · Chaneins</small></span></span>'


def head(title, desc, cur):
    def a(h, t, cls=''):
        return f'<a href="{h}"{" class="+cls if cls else ""}{" aria-current=page" if h == cur else ""}>{t}</a>'
    items = a('index.html', 'Accueil') + ''.join(a(h, t) for h, t in NAV) + a('contact.html', 'Demander un devis', 'hl')
    return f'''<!doctype html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#0f0d0a">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="{A}logo.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,600;0,700;0,800;0,900;1,300&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css?v={V}">
</head><body>
<div id="bar"></div>
<header class="top">
<a class="logo" href="index.html" aria-label="FL2T Menuiserie Agencement, accueil">{logo()}</a>
<nav class="nav" aria-label="Navigation principale"><button class="stop" type="button" aria-label="Fermer le menu"><span>MENU</span></button>{items}</nav>
<span class="side"><a class="tel" href="{TELH}" aria-label="Appeler le {TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg><span>{TEL}</span></a></span>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</header>
<main>'''


def foot():
    return f'''</main>
<footer><div class="wrap"><div class="fg">
<div>{logo('big')}<p>Menuisier, charpentier et ébéniste de formation, installé à Chaneins (Ain). Pose d’ouvrages d’aménagement intérieur et extérieur, en neuf comme en rénovation. Qualibat RGE.</p></div>
<div><h4 class="micro">Savoir-faire</h4><ul><li><a href="prestations.html">Fenêtres et portes</a></li><li><a href="prestations.html#interieur">Cuisines, placards, parquets</a></li><li><a href="prestations.html#exterieur">Volets, portes de garage, pergolas</a></li><li><a href="realisations.html">Réalisations</a></li></ul></div>
<div><h4 class="micro">Contact</h4><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="contact.html">Demander un devis</a></li></ul></div>
<div><h4 class="micro">Atelier</h4><ul><li>{ADR[0]}</li><li>{ADR[1]}</li><li>{HOR}</li></ul></div>
</div></div>
<div class="fw" aria-hidden="true">FL2T</div>
<div class="fb micro"><span class="pad">© FL2T Menuiserie Agencement</span><span class="pad">Maquette de site · Le Génie Numérique</span></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{A}main.js?v={V}"></script></body></html>'''


def cta(t='Un projet <em>sur mesure</em> ?'):
    return f'''<section class="sec cta"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.6rem">Neuf et rénovation · Chaneins et alentour</span><h2 class="sp">{t}</h2>
<div class="row rv">{pill('Demander un devis', 'contact.html', 'blue')}{pill(TEL, TELH, 'ghost')}</div></div></section>'''


def pagehead(crumb, h1, lead, img, img2=None, extra=''):
    t2 = tile(img2, 'small', lazy=False) if img2 else ''
    return f'''<section class="ph"><div class="wrap"><div class="crumb micro"><a href="index.html">Accueil</a> / {crumb}</div><h1 class="sp">{h1}</h1><p class="lead rv">{lead}</p>{extra}</div>{tile(img, lazy=False)}{t2}</section>'''


def faq(its):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in its) + '</div>'


def ab(before, after, cap):
    return f'''<div><div class="ab rv"><img src="{PH}{before}.webp" alt="Avant : {cap}" loading="lazy"><img class="af" src="{PH}{after}.webp" alt="Après : {cap}" loading="lazy"><span class="hd"></span><span class="lb l micro">Avant</span><span class="lb r micro">Après</span><input type="range" min="0" max="100" value="50" aria-label="Comparer avant et après : {cap}"></div><p class="abc">{cap}</p></div>'''


AVANT_APRES = ab('porte-avant', 'porte-apres', 'Porte d’entrée : le bois remplacé par du PVC chêne doré') + ab('porte-avant-int', 'porte-apres-int', 'La même porte, côté intérieur')

# vraies réalisations (site fl2t-agencement.fr)
GAL = [('verriere', 'Intérieur', 'Verrière aluminium'), ('porte-apres', 'Extérieur', 'Porte PVC chêne doré'),
       ('cuisine', 'Intérieur', 'Cuisine'), ('ouverture', 'Intérieur', 'Ouverture entre cuisine et séjour'),
       ('porte-apres-int', 'Extérieur', 'Porte PVC, côté intérieur'), ('porte-avant', 'Extérieur', 'La porte en bois, avant le remplacement')]


def gal(items):
    return '<div class="gal">' + ''.join(f'<figure class="rv" data-c="{c}" style="--d:{(i % 3) * .07}s"><img src="{PH}{k}.webp" alt="{t}" loading="lazy"><figcaption><span class="micro">{c}</span>{t}</figcaption></figure>' for i, (k, c, t) in enumerate(items)) + '</div>'


AVIS = [('Si vous cherchez un artisan qui respecte les rendez-vous, les délais, un travail soigné et propre, je vous recommande fortement FL2T Agencement. Merci Fabrice pour ton professionnalisme.', 'Alain', 'avis Google, il y a un an'),
        ('Menuisier au top. Il m’a refait en rénovation toutes les fenêtres et portes-fenêtres de ma maison ; travail parfait ; personne agréable et minutieuse ; je le recommande sans hésitation.', 'Franck', 'avis Google, il y a un an'),
        ('Portail. Très bien.', 'Alain', 'avis Obat, 20 novembre 2025')]


def avis():
    return '<div class="avis">' + ''.join(f'<blockquote class="rv"><p>« {t} »</p><cite><b>{n}</b> · {s} · 5/5</cite></blockquote>' for t, n, s in AVIS) + '</div>'


FAQ_DEVIS = ('Comment demander un devis ?', f'Par téléphone au {TEL}, ou avec le formulaire de la page Contact.')
FAQ_RGE = ('Êtes-vous certifié ?', 'Oui : FL2T est certifié Qualibat RGE (n° E-E205037) et adhérent de la CAPEB.')
FAQ_ZONE = ('Où intervenez-vous ?', 'Depuis Chaneins, dans l’Ain et jusqu’à Lyon : par exemple, le remplacement d’une porte d’entrée sur Lyon.')
FAQ_SAV = ('Et après la pose ?', 'Un suivi de qualité, grâce à un service après-vente réactif.')


def pages():
    P = {}
    hero_tiles = [('t1', 'verriere'), ('t2', 'porte-apres'), ('t3', 'cuisine'), ('t4', 'ouverture'), ('t5', 'porte-apres-int'), ('t6', 'porte-avant'), ('t7', 'verriere')]
    ht = ''.join(f'<figure class="tile {c}"><div class="fl"><div class="in"><img src="{PH}{f}.webp" alt=""></div></div></figure>' for c, f in hero_tiles)
    stack = ''.join(tile(f'{PH}{f}.webp') for f in ['porte-avant', 'porte-apres', 'ouverture', 'verriere', 'cuisine', 'porte-apres-int', 'verriere', 'porte-apres'])
    wall_imgs = ['verriere', 'porte-apres', 'cuisine', 'ouverture', 'porte-apres-int', 'porte-avant']
    wall = ''.join(tile(f'{PH}{wall_imgs[i % len(wall_imgs)]}.webp') for i in range(54))
    items = [('prestations.html', '01', 'Fenêtres et portes', 'PVC ou aluminium, pose en feuillure, SAS d’entrée.', 'porte-apres'),
             ('prestations.html#interieur', '02', 'Verrières', 'Pour ouvrir une pièce sans perdre la lumière.', 'verriere'),
             ('prestations.html#interieur', '03', 'Cuisines et placards', 'Plans de travail en bois, placards, dressings.', 'cuisine'),
             ('prestations.html#interieur', '04', 'Parquets et boiseries', 'Parquet massif ou flottant, boiseries intérieures.', 'ouverture'),
             ('prestations.html#exterieur', '05', 'Volets et extérieur', 'Volets roulants, stores, portes de garage, pergolas, terrasses.', 'porte-apres-int')]
    pl = ''.join(f'<a href="{h}"><span class="micro mute">{n}</span><span class="nm">{t}</span><span class="d">{d}<b>Neuf et rénovation</b></span></a>' for h, n, t, d, _ in items)
    prev = ''.join(tile(f'{PH}{it[4]}.webp', 'on' if i == 0 else '') for i, it in enumerate(items))
    track = ''.join(f'<figure class="tile"><img src="{PH}{f}.webp" alt="{l}" loading="lazy"><span class="tag">{l}</span></figure>' for f, l in [('verriere', 'Verrière aluminium'), ('porte-apres', 'Porte PVC chêne doré'), ('cuisine', 'Cuisine'), ('ouverture', 'Ouverture'), ('porte-apres-int', 'Porte, côté intérieur'), ('porte-avant', 'Avant le chantier')])
    steps = [('Les matériaux', 'Bois, PVC ou aluminium : le choix se fait avec vous.'),
             ('La pose', 'Pose complète, intérieure ou extérieure, avec le souci du détail.'),
             ('Le suivi', 'Un service après-vente réactif.')]
    st = ''.join(f'<div class="stp"><div class="n">{i + 1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(steps))
    mq = ''.join(f'<span>{x}</span>' for x in ['Fenêtres', 'Portes', 'Verrières', 'Parquets', 'Cuisines', 'Placards', 'Volets', 'Pergolas'] * 2)

    P['index.html'] = head('FL2T Menuiserie Agencement — Menuisier à Chaneins (Ain)', 'FL2T Menuiserie Agencement à Chaneins : fenêtres, portes, verrières, parquets, cuisines et aménagements sur mesure, en neuf comme en rénovation. Qualibat RGE.', 'index.html') + f'''
<section class="hero">
<div class="cap micro c1"><b>Chaneins</b>dans l’Ain</div>
<div class="cap micro c2"><b>Neuf</b>et rénovation</div>
<div class="cap micro c3"><b>RGE</b>Qualibat</div>
<div class="go">{pill('Demander un devis', 'contact.html')}</div>
{ht}
<p class="para">Votre artisan local pour vos fenêtres, portes et aménagements sur mesure.</p>
<h1 class="word">FL2T</h1>
<div class="scrollhint micro"><i></i>Défiler</div>
</section>

<div class="mq" aria-hidden="true"><div>{mq}</div></div>

<section class="sec"><div class="wrap fin"><div><span class="micro mute" style="display:block;margin-bottom:1.4rem">Votre menuisier à Chaneins</span><h2 class="sp">Un savoir-faire <em>artisanal</em></h2>
<p class="lead rv" style="margin:1.4rem 0 2rem">Menuisier, charpentier et ébéniste de formation, je réalise la pose complète d’ouvrages d’aménagement intérieur et extérieur, en neuf comme en rénovation. Fenêtres, portes, parquets, cuisines, boiseries.</p>
<ul class="checks rv" style="margin-bottom:2rem"><li><span><b>Du choix des matériaux</b> jusqu’à la pose.</span></li><li><span><b>Le souci du détail</b> et de la durabilité.</span></li><li><span><b>Un service après-vente</b> réactif.</span></li></ul>{pill('Voir les réalisations', 'realisations.html', 'blue')}<div class="rge rv"><img src="{A}rge.webp" alt="Qualibat RGE"><span class="micro mute">Qualibat RGE<br>n° E-E205037</span></div></div>{tile(PH + 'verriere.webp', '', par=8, alt='Verrière aluminium')}</div></section>

<section class="story"><span class="micro mute m3">Chantier après chantier</span>
<h2><span class="w">Chaque</span> <span class="w">projet</span> <span class="w">est</span> <span class="w">mené</span> <span class="w">avec</span> <span class="w"><em>sérieux</em></span></h2>
<div class="stack">{stack}</div>
<p class="micro mute m1">Bois, PVC, aluminium. Particuliers et professionnels.</p><span class="micro mute m2">Pose complète</span></section>

<section class="sec" id="avant-apres"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Faites glisser</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Avant, <em>après</em></h2><div class="abw">{AVANT_APRES}</div></div></section>

<section class="wall"><div class="grid">{wall}</div><div class="mid"><span class="micro mute">Neuf et rénovation</span><h2>Nos <em>réalisations</em></h2>{pill('Voir les réalisations', 'realisations.html', 'blue')}</div></section>

<section class="sec" id="services"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Prestations</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,4rem)">De quoi avez-vous <em>besoin ?</em></h2>
<div class="plist">{pl}</div></div><div class="prev">{prev}</div></section>

<section class="hz"><div class="pin"><div class="wrap top2"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Réalisations</span><h2>Sur les <em>chantiers</em></h2></div>{pill('Toutes les réalisations', 'realisations.html')}</div>
<div class="track">{track}</div></div></section>

<section class="sec"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Ils l’ont fait venir</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Ce qu’ils <em>en disent</em></h2>{avis()}</div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Votre projet</span><h2 class="sp">Du choix <em>à la pose</em></h2><div class="steps">{st}</div></div></section>
{cta()}''' + foot()

    interieur = f'''
<section class="sec" id="interieur" style="padding-top:0"><div class="wrap fin"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Agencement intérieur</span><h2 class="sp">Chaque pièce <em>compte</em></h2>
<p class="lead rv" style="margin-top:1.4rem">Verrières, cuisines et plans de travail en bois, placards et dressings, parquets massifs ou flottants, boiseries intérieures.</p></div>{tile(PH + 'cuisine.webp', '', par=8, alt='Cuisine')}</div></section>
<section class="sec" id="exterieur" style="padding-top:0"><div class="wrap fin"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Extérieur</span><h2 class="sp">Fermer, <em>protéger</em></h2>
<p class="lead rv" style="margin-top:1.4rem">Volets roulants, stores, portes de garage, portails, pergolas et vérandas, terrasses. Jusqu’à la mise hors d’eau et hors d’air d’une maison individuelle.</p></div>{tile(PH + 'porte-apres.webp', '', par=8, alt='Porte PVC chêne doré')}</div></section>'''
    checks = [('PVC ou aluminium :', 'fenêtres, portes, portes-fenêtres.'), ('Pose en feuillure :', 'en rénovation comme en neuf.'), ('SAS d’entrée', 'et portes de garage.'), ('Service après-vente', 'réactif.')]
    cl = ''.join(f'<li><span><b>{a}</b> {b}</span></li>' for a, b in checks)
    extra = f'<div class="row rv" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:2.2rem">{pill("Demander un devis", "contact.html", "blue")}{pill(TEL, TELH, "ghost")}</div>'
    P['prestations.html'] = head('Prestations — FL2T Menuiserie Agencement, Chaneins', 'Fenêtres et portes PVC ou aluminium, verrières, cuisines, placards, parquets, volets, portes de garage, pergolas : les prestations de FL2T à Chaneins (Ain).', 'prestations.html') + pagehead('Prestations', 'Fenêtres, portes <em>et agencement</em>', 'L’ensemble de la pose, à l’intérieur comme à l’extérieur.', PH + 'porte-apres.webp', PH + 'verriere.webp', extra) + f'''
<section class="sec"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Ouvertures</span><h2 class="sp">Isoler, <em>sécuriser</em></h2><p class="lead rv" style="margin-top:1.4rem">Remplacement de fenêtres, portes et portes-fenêtres, en neuf et en rénovation.</p></div><ul class="checks rv">{cl}</ul></div></section>{interieur}
<section class="sec" style="padding-top:0"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Questions fréquentes</span><h2 class="sp">On vous <em>répond</em></h2></div><div class="rv">{faq([FAQ_RGE, FAQ_ZONE, FAQ_SAV, FAQ_DEVIS])}</div></div></section>''' + cta() + foot()

    P['realisations.html'] = head('Réalisations — FL2T Menuiserie Agencement, Chaneins', 'Verrière aluminium, porte PVC chêne doré, cuisine : quelques chantiers de FL2T Menuiserie Agencement.', 'realisations.html') + pagehead('Réalisations', 'Nos <em>réalisations</em>', 'Verrière, porte d’entrée, cuisine : des chantiers, en photos.', PH + 'verriere.webp', PH + 'porte-apres.webp') + f'''
<section class="sec"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.2rem">Faites glisser</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Avant, <em>après</em></h2><div class="abw">{AVANT_APRES}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="flt" data-t=".gal figure"><button class="on" data-f="*">Tout</button><button data-f="Intérieur">Intérieur</button><button data-f="Extérieur">Extérieur</button></div>{gal(GAL)}<p class="note" style="margin-top:2rem">Photos de chantiers publiées par FL2T Menuiserie Agencement.</p></div></section>''' + cta() + foot()

    P['contact.html'] = head('Contact et devis — FL2T Menuiserie Agencement, Chaneins', f'Demandez votre devis à FL2T Menuiserie Agencement : {TEL}. {ADR[0]}, {ADR[1]}.', 'contact.html') + pagehead('Contact', 'Parlons de <em>votre projet</em>', 'Fenêtres, portes, verrière, cuisine, parquet ou extérieur : décrivez votre projet.', PH + 'ouverture.webp') + f'''
<section class="sec" id="contact"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Coordonnées</span><h2 class="sp">Un appel <em>suffit</em></h2>
<div class="contactline rv" style="margin-top:2rem"><a href="{TELH}">{TEL}</a></div>
<p class="lead rv" style="margin-top:1.6rem">{ADR[0]}<br>{ADR[1]}</p>
<div class="hor rv"><span><b>Lundi au vendredi</b> : 7 h 30 – 12 h, 12 h 30 – 16 h 30</span><span>Samedi et dimanche : fermé</span><span class="mute">Horaires à confirmer avec l’entreprise</span></div></div>
<form class="f calc rv"><div class="r2"><div class="fld"><label for="n">Nom</label><input id="n" required></div><div class="fld"><label for="t">Téléphone</label><input id="t" type="tel" required></div></div>
<div class="fld"><label for="e">E-mail</label><input id="e" type="email"></div>
<div class="r2"><div class="fld"><label for="p">Projet</label><select id="p"><option>Fenêtres ou portes</option><option>Verrière</option><option>Cuisine, placard, dressing</option><option>Parquet ou boiseries</option><option>Volets, store, porte de garage</option><option>Pergola, terrasse</option><option>Autre</option></select></div><div class="fld"><label for="v">Commune</label><input id="v"></div></div>
<div class="fld"><label for="m">Votre projet en quelques mots</label><textarea id="m" rows="4" placeholder="Dimensions, matériaux, neuf ou rénovation…"></textarea></div>
<button class="pill blue" type="submit" style="justify-self:start"><span class="r"><span>Envoyer</span><span>Envoyer</span></span><b>↗</b></button><div class="ok">Merci ! (Maquette : aucun message n’est envoyé.)</div></form></div></section>''' + foot()
    return P


for k, v in pages().items():
    open(os.path.join(OUT, k), 'w', encoding='utf-8').write(v)
print('ok')
