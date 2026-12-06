#!/usr/bin/env python3
"""GTMaps sitesi üretici: 5 dilde açılış sayfası + sürüm notları (statik HTML, JS yok).

Çıktı: index.html + surum-notlari.html (tr, kök); en/ de/ es/ fr/ altında index.html + notes.html.
privacy.html elle yazılmıştır, dokunulmaz. Yeni sürüm notu: SURUMLER listesinin başına ekle, `python3 uret.py` çalıştır.
Görseller: img/sahne.jpg (Magnific), img/ekran/<dil>/*.jpg (UI testinden gerçek ekranlar).
"""
import html
import os

BASE = "https://berkinefeavci.github.io/gtmaps/"
ISSUES = "https://github.com/berkinefeavci/gtmaps/issues/new"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
LANGS = ["tr", "en", "de", "es", "fr"]
NAMES = {"tr": "Türkçe", "en": "English", "de": "Deutsch", "es": "Español", "fr": "Français"}

T = {
    "tr": {
        "title": "GTMaps: Oyun tarzı navigasyon, kilit ekranında mini harita",
        "desc": "Eğik 3B harita, ışıklı rota, kilit ekranında canlı mini harita ve hız sınırı. iPhone için oyun tarzı navigasyon.",
        "h1": "Yol tarifi, oyun gibi", "lead": "Eğik 3B harita, ışıklı rota, kilit ekranında canlı mini harita ve bulunduğun yolun hız sınırı. iPhone için.",
        "badge": "iPhone · App Store'da yakında", "chips": ["Eğik 3B harita", "Kilit ekranında harita", "Hız sınırı ve uyarı"],
        "feat_h": "Her şey tek bakışta",
        "feats": [
            ("Oyun gibi sürüş", "Eğik 3B harita, gece ve gündüz görünümü. Haritaya dokun, hedef orası olsun."),
            ("Kilit ekranında harita", "Üstte yol tarifi, altında eğik mini harita. Sıradaki dönüş Dynamic Island'da."),
            ("Hız sınırı ve uyarı", "Bulunduğun yolun hız sınırı ekranda; aşınca panel uyarır. Konuşan ses yok, kısa sinyal sesleri var."),
            ("Kısayollar", "Ana ekran ve kilit ekranı widget'ları, Denetim Merkezi'nden arama, Siri ile \"Eve git\"."),
            ("Ara duraklar", "Rotaya akaryakıt, kafe ya da otopark ekle.", "Premium"),
            ("Renk temaları", "Panel ve rota için bütün renkler.", "Premium"),
        ],
        "shots_h": "Gerçek uygulama ekranları",
        "shot_caps": ["Gece sürüş", "Kilit ekranı", "Hız uyarısı", "Ara durak", "Premium"],
        "prem_h": "Ücretsiz başla, Premium'la aç",
        "free_h": "Her zaman ücretsiz", "free": ["Harita, rota ve sürüş ekranı", "Hız sınırı", "Kilit ekranı kartı", "Widget'lar"],
        "prem_t": "Premium", "prem": ["Bütün renk temaları", "Rotaya ara durak", "Hız kamerası uyarısı (Türkiye)"],
        "prem_note": "Premium aylık abonelik ya da tek seferlik ömür boyu satın alma olarak sunulur.",
        "sup_h": "Destek", "sup": 'Bir sorun mu yaşadın ya da önerin mi var? <a href="%s">Buradan yaz</a>; en geç birkaç gün içinde dönüş yaparız.' % ISSUES,
        "faq_h": "Sık sorulanlar",
        "faq": [("Premium'u nasıl iptal ederim?", "iPhone'da Ayarlar › Apple Kimliği › Abonelikler › GTMaps."),
                ("Satın alımım görünmüyor.", "GTMaps › Ayarlar › Premium › \"Satın alımları geri yükle\"."),
                ("Kilit ekranında harita çıkmıyor.", "Ayarlar › GTMaps › Canlı Etkinlikler açık olmalı.")],
        "privacy": "Gizlilik Politikası", "terms": "Kullanım Koşulları", "notes": "Sürüm notları", "home": "Ana sayfa",
        "attrib": "Harita verisi © OpenStreetMap katkıcıları · Karolar: OpenFreeMap · Rota ve arama: Apple Haritalar",
        "notes_h": "Sürüm notları", "notes_lead": "GTMaps'te neler değişti. En yeni üstte.",
        "released": "Yayına hazırlanıyor", "first": "İlk sürüm",
    },
    "en": {
        "title": "GTMaps: Game-style navigation with a minimap on your lock screen",
        "desc": "Tilted 3D map, glowing route, a live minimap on your lock screen and the speed limit of your road. Game-style navigation for iPhone.",
        "h1": "Directions that feel like a game", "lead": "A tilted 3D map, a glowing route, a live minimap on your lock screen and the speed limit of your road. For iPhone.",
        "badge": "iPhone · coming soon to the App Store", "chips": ["Tilted 3D map", "Lock screen minimap", "Speed limit and warning"],
        "feat_h": "Everything at a glance",
        "feats": [
            ("Drive like a game", "Tilted 3D map with day and night looks. Tap the map to set your destination."),
            ("Map on your lock screen", "Directions on top, a tilted minimap below. The next turn sits in the Dynamic Island."),
            ("Speed limit and warning", "The limit of your road is on screen and the panel warns you when you go over. No talking voice, just short sound cues."),
            ("Shortcuts", "Home Screen and Lock Screen widgets, search from Control Center, \"Go home\" with Siri."),
            ("Stops along the way", "Add fuel, coffee or parking to your route.", "Premium"),
            ("Color themes", "Every color for the panel and the route.", "Premium"),
        ],
        "shots_h": "Real app screens",
        "shot_caps": ["Night drive", "Lock screen", "Speed warning", "Route stop", "Premium"],
        "prem_h": "Start free, unlock more with Premium",
        "free_h": "Always free", "free": ["Map, routing and driving screen", "Speed limit", "Lock screen card", "Widgets"],
        "prem_t": "Premium", "prem": ["Every color theme", "Stops along the route", "Speed camera alerts (Turkey)"],
        "prem_note": "Premium is a monthly subscription or a one-time lifetime purchase.",
        "sup_h": "Support", "sup": 'Found a problem or have an idea? <a href="%s">Write to us here</a>; we usually reply within a few days.' % ISSUES,
        "faq_h": "FAQ",
        "faq": [("How do I cancel Premium?", "On your iPhone: Settings › Apple Account › Subscriptions › GTMaps."),
                ("My purchase is missing.", "GTMaps › Settings › Premium › \"Restore purchases\"."),
                ("No map on the lock screen.", "Settings › GTMaps › Live Activities must be on.")],
        "privacy": "Privacy Policy", "terms": "Terms of Use", "notes": "Release notes", "home": "Home",
        "attrib": "Map data © OpenStreetMap contributors · Tiles: OpenFreeMap · Routing and search: Apple Maps",
        "notes_h": "Release notes", "notes_lead": "What changed in GTMaps. Newest first.",
        "released": "Getting ready for release", "first": "First release",
    },
    "de": {
        "title": "GTMaps: Navigation wie im Spiel, Minikarte am Sperrbildschirm",
        "desc": "Geneigte 3D-Karte, leuchtende Route, Live-Minikarte am Sperrbildschirm und das Tempolimit deiner Straße. Navigation wie im Spiel für iPhone.",
        "h1": "Navigation wie im Spiel", "lead": "Geneigte 3D-Karte, leuchtende Route, eine Live-Minikarte am Sperrbildschirm und das Tempolimit deiner Straße. Für iPhone.",
        "badge": "iPhone · bald im App Store", "chips": ["Geneigte 3D-Karte", "Karte am Sperrbildschirm", "Tempolimit und Warnung"],
        "feat_h": "Alles auf einen Blick",
        "feats": [
            ("Fahren wie im Spiel", "Geneigte 3D-Karte mit Tag- und Nachtansicht. Tippe auf die Karte, um dein Ziel zu setzen."),
            ("Karte am Sperrbildschirm", "Oben die Wegbeschreibung, darunter eine geneigte Minikarte. Die nächste Abbiegung in der Dynamic Island."),
            ("Tempolimit und Warnung", "Das Limit deiner Straße steht auf dem Bildschirm, das Panel warnt bei Überschreitung. Keine Sprachansage, nur kurze Signaltöne."),
            ("Kurzbefehle", "Widgets für Home- und Sperrbildschirm, Suche im Kontrollzentrum, „Nach Hause“ mit Siri."),
            ("Zwischenstopps", "Füge Tankstelle, Café oder Parkplatz zur Route hinzu.", "Premium"),
            ("Farbthemen", "Alle Farben für Leiste und Route.", "Premium"),
        ],
        "shots_h": "Echte App-Ansichten",
        "shot_caps": ["Nachtfahrt", "Sperrbildschirm", "Tempowarnung", "Zwischenstopp", "Premium"],
        "prem_h": "Gratis starten, mehr mit Premium",
        "free_h": "Immer gratis", "free": ["Karte, Route und Fahransicht", "Tempolimit", "Sperrbildschirmkarte", "Widgets"],
        "prem_t": "Premium", "prem": ["Alle Farbthemen", "Zwischenstopps auf der Route", "Blitzerwarnung (Türkei)"],
        "prem_note": "Premium gibt es im Monatsabo oder als einmaligen Kauf auf Lebenszeit.",
        "sup_h": "Support", "sup": 'Ein Problem oder eine Idee? <a href="%s">Schreib uns hier</a>; wir antworten in der Regel innerhalb weniger Tage.' % ISSUES,
        "faq_h": "Häufige Fragen",
        "faq": [("Wie kündige ich Premium?", "Auf dem iPhone: Einstellungen › Apple Account › Abonnements › GTMaps."),
                ("Mein Kauf wird nicht angezeigt.", "GTMaps › Einstellungen › Premium › „Käufe wiederherstellen“."),
                ("Keine Karte am Sperrbildschirm.", "Einstellungen › GTMaps › Live-Aktivitäten muss aktiviert sein.")],
        "privacy": "Datenschutz", "terms": "Nutzungsbedingungen", "notes": "Versionshinweise", "home": "Startseite",
        "attrib": "Kartendaten © OpenStreetMap-Mitwirkende · Kacheln: OpenFreeMap · Routen und Suche: Apple Karten",
        "notes_h": "Versionshinweise", "notes_lead": "Was sich in GTMaps geändert hat. Neueste zuerst.",
        "released": "Wird für die Veröffentlichung vorbereitet", "first": "Erste Version",
    },
    "es": {
        "title": "GTMaps: navegación como en un juego, minimapa en la pantalla de bloqueo",
        "desc": "Mapa 3D inclinado, ruta luminosa, minimapa en vivo en la pantalla de bloqueo y el límite de velocidad de tu vía. Navegación como en un juego para iPhone.",
        "h1": "Indicaciones como en un juego", "lead": "Mapa 3D inclinado, ruta luminosa, un minimapa en vivo en la pantalla de bloqueo y el límite de velocidad de tu vía. Para iPhone.",
        "badge": "iPhone · próximamente en la App Store", "chips": ["Mapa 3D inclinado", "Minimapa en el bloqueo", "Límite de velocidad y aviso"],
        "feat_h": "Todo de un vistazo",
        "feats": [
            ("Conduce como en un juego", "Mapa 3D inclinado con vista de día y de noche. Toca el mapa para fijar tu destino."),
            ("Mapa en la pantalla de bloqueo", "Indicaciones arriba y un minimapa inclinado debajo. El próximo giro, en la Dynamic Island."),
            ("Límite de velocidad y aviso", "El límite de tu vía aparece en pantalla y el panel te avisa si lo superas. Sin voz, solo sonidos cortos."),
            ("Atajos", "Widgets para la pantalla de inicio y de bloqueo, búsqueda desde el Centro de control, «Ir a casa» con Siri."),
            ("Paradas en la ruta", "Añade gasolinera, café o aparcamiento a tu ruta.", "Premium"),
            ("Temas de color", "Todos los colores para el panel y la ruta.", "Premium"),
        ],
        "shots_h": "Pantallas reales de la app",
        "shot_caps": ["Conducción nocturna", "Pantalla de bloqueo", "Aviso de velocidad", "Parada en ruta", "Premium"],
        "prem_h": "Empieza gratis, amplía con Premium",
        "free_h": "Siempre gratis", "free": ["Mapa, ruta y vista de conducción", "Límite de velocidad", "Tarjeta de bloqueo", "Widgets"],
        "prem_t": "Premium", "prem": ["Todos los temas de color", "Paradas en la ruta", "Avisos de radares (Turquía)"],
        "prem_note": "Premium es una suscripción mensual o una compra única de por vida.",
        "sup_h": "Soporte", "sup": '¿Has encontrado un problema o tienes una idea? <a href="%s">Escríbenos aquí</a>; solemos responder en pocos días.' % ISSUES,
        "faq_h": "Preguntas frecuentes",
        "faq": [("¿Cómo cancelo Premium?", "En el iPhone: Ajustes › Cuenta de Apple › Suscripciones › GTMaps."),
                ("No veo mi compra.", "GTMaps › Ajustes › Premium › «Restaurar compras»."),
                ("No aparece el mapa en la pantalla de bloqueo.", "Ajustes › GTMaps › Actividades en directo debe estar activado.")],
        "privacy": "Política de privacidad", "terms": "Términos de uso", "notes": "Notas de versión", "home": "Inicio",
        "attrib": "Datos del mapa © colaboradores de OpenStreetMap · Teselas: OpenFreeMap · Rutas y búsqueda: Apple Mapas",
        "notes_h": "Notas de versión", "notes_lead": "Qué ha cambiado en GTMaps. Lo más nuevo, primero.",
        "released": "En preparación para el lanzamiento", "first": "Primera versión",
    },
    "fr": {
        "title": "GTMaps : guidage comme dans un jeu, mini-carte à l'écran verrouillé",
        "desc": "Carte 3D inclinée, trajet lumineux, mini-carte en direct à l'écran verrouillé et limitation de vitesse de ta route. Guidage comme dans un jeu pour iPhone.",
        "h1": "Le guidage comme dans un jeu", "lead": "Carte 3D inclinée, trajet lumineux, mini-carte en direct à l'écran verrouillé et limitation de vitesse de ta route. Pour iPhone.",
        "badge": "iPhone · bientôt sur l'App Store", "chips": ["Carte 3D inclinée", "Mini-carte écran verrouillé", "Limitation et alerte"],
        "feat_h": "Tout en un coup d'œil",
        "feats": [
            ("Conduis comme dans un jeu", "Carte 3D inclinée, vue de jour et de nuit. Touche la carte pour choisir ta destination."),
            ("Carte à l'écran verrouillé", "Le guidage en haut, une mini-carte inclinée en dessous. Le prochain virage dans la Dynamic Island."),
            ("Limitation de vitesse et alerte", "La limitation de ta route est à l'écran et le panneau t'alerte en cas de dépassement. Pas de voix, de courts signaux sonores."),
            ("Raccourcis", "Widgets pour l'écran d'accueil et l'écran verrouillé, recherche depuis le Centre de contrôle, « Rentrer » avec Siri."),
            ("Étapes sur le trajet", "Ajoute une station-service, un café ou un parking à ton itinéraire.", "Premium"),
            ("Thèmes de couleur", "Toutes les couleurs pour le panneau et l'itinéraire.", "Premium"),
        ],
        "shots_h": "Vrais écrans de l'app",
        "shot_caps": ["Conduite de nuit", "Écran verrouillé", "Alerte de vitesse", "Étape en route", "Premium"],
        "prem_h": "Gratuit, plus avec Premium",
        "free_h": "Toujours gratuit", "free": ["Carte, itinéraire et vue de conduite", "Limitation de vitesse", "Carte de l'écran verrouillé", "Widgets"],
        "prem_t": "Premium", "prem": ["Tous les thèmes de couleur", "Étapes sur le trajet", "Alertes radars (Turquie)"],
        "prem_note": "Premium est un abonnement mensuel ou un achat unique à vie.",
        "sup_h": "Assistance", "sup": 'Un problème ou une idée ? <a href="%s">Écris-nous ici</a> ; nous répondons en général en quelques jours.' % ISSUES,
        "faq_h": "Questions fréquentes",
        "faq": [("Comment annuler Premium ?", "Sur l'iPhone : Réglages › Compte Apple › Abonnements › GTMaps."),
                ("Mon achat n'apparaît pas.", "GTMaps › Réglages › Premium › « Restaurer les achats »."),
                ("Pas de carte à l'écran verrouillé.", "Réglages › GTMaps › Activités en direct doit être activé.")],
        "privacy": "Confidentialité", "terms": "Conditions d'utilisation", "notes": "Notes de version", "home": "Accueil",
        "attrib": "Données cartographiques © contributeurs OpenStreetMap · Tuiles : OpenFreeMap · Itinéraires et recherche : Apple Plans",
        "notes_h": "Notes de version", "notes_lead": "Ce qui a changé dans GTMaps. Le plus récent d'abord.",
        "released": "En préparation pour la sortie", "first": "Première version",
    },
}

# Sürüm notları: en yeni üstte. Her sürüm: (numara, {dil: [madde, ...]}). Yayın tarihi eklenince "date" alanı konur.
SURUMLER = [
    ("1.0", None, {
        "tr": ["Eğik 3B harita, gece ve gündüz görünümü", "Haritaya dokun, hedef orası olsun", "Bulunduğun yolun hız sınırı ve aşınca uyarı",
               "Kasis, gişe ve keskin viraj uyarıları (Türkiye)", "Kilit ekranında yol tarifi ve eğik mini harita; Dynamic Island'da sıradaki dönüş",
               "Ana ekran ve kilit ekranı widget'ları, Denetim Merkezi, Siri ile \"Eve git\"",
               "Premium: bütün renk temaları, rotaya ara durak, hız kamerası uyarısı (Türkiye)"],
        "en": ["Tilted 3D map with day and night looks", "Tap the map to set your destination", "Speed limit of your road, with a warning when you go over",
               "Speed bump, toll and sharp-curve alerts (Turkey)", "Directions and a tilted minimap on your lock screen; next turn in the Dynamic Island",
               "Home Screen and Lock Screen widgets, Control Center, \"Go home\" with Siri",
               "Premium: every color theme, stops along the route, speed camera alerts (Turkey)"],
        "de": ["Geneigte 3D-Karte mit Tag- und Nachtansicht", "Tippe auf die Karte, um dein Ziel zu setzen", "Tempolimit deiner Straße mit Warnung bei Überschreitung",
               "Warnungen vor Bodenwellen, Mautstellen und scharfen Kurven (Türkei)", "Wegbeschreibung und geneigte Minikarte am Sperrbildschirm; nächste Abbiegung in der Dynamic Island",
               "Widgets für Home- und Sperrbildschirm, Kontrollzentrum, „Nach Hause“ mit Siri",
               "Premium: alle Farbthemen, Zwischenstopps auf der Route, Blitzerwarnung (Türkei)"],
        "es": ["Mapa 3D inclinado con vista de día y de noche", "Toca el mapa para fijar tu destino", "Límite de velocidad de tu vía, con aviso si lo superas",
               "Avisos de badenes, peajes y curvas cerradas (Turquía)", "Indicaciones y minimapa inclinado en la pantalla de bloqueo; próximo giro en la Dynamic Island",
               "Widgets para la pantalla de inicio y de bloqueo, Centro de control, «Ir a casa» con Siri",
               "Premium: todos los temas de color, paradas en la ruta, avisos de radares (Turquía)"],
        "fr": ["Carte 3D inclinée, vue de jour et de nuit", "Touche la carte pour choisir ta destination", "Limitation de vitesse de ta route, avec alerte en cas de dépassement",
               "Alertes ralentisseurs, péages et virages serrés (Turquie)", "Guidage et mini-carte inclinée à l'écran verrouillé ; prochain virage dans la Dynamic Island",
               "Widgets pour l'écran d'accueil et l'écran verrouillé, Centre de contrôle, « Rentrer » avec Siri",
               "Premium : tous les thèmes de couleur, étapes sur le trajet, alertes radars (Turquie)"],
    }),
]

SHOTS = ["surus-gece", "kilit-gece", "hiz-uyarisi", "ara-durak", "premium"]
e = html.escape


def prefix(lang):
    return "" if lang == "tr" else "../"


def url(lang, page):
    d = "" if lang == "tr" else lang + "/"
    name = {"index": "", "notes": "surum-notlari.html" if lang == "tr" else "notes.html"}[page]
    return BASE + d + name


def head(lang, title, desc, page):
    p = prefix(lang)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (l, url(l, page)) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s">' % url("en", page)
    return ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s">%s'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:image" content="%simg/sahne.jpg">'
            '<meta name="theme-color" content="#070B1F"><link rel="stylesheet" href="%sstyle.css">'
            '<link rel="icon" href="%sfavicon.png"><link rel="apple-touch-icon" href="%sapple-touch-icon.png"></head>'
            % (lang, e(title), e(desc), url(lang, page), alts, e(title), e(desc), BASE, p, p, p))


def nav(lang, page):
    p = prefix(lang)
    home = (p or "./") if lang != "tr" else "./"
    notes = "notes.html" if lang != "tr" else "surum-notlari.html"
    other = {"index": ("" if True else ""), "notes": ""}
    langs = []
    for l in LANGS:
        if page == "index":
            href = ("../" if lang != "tr" else "") + ("" if l == "tr" else l + "/")
            href = href or "./"
        else:
            href = ("../" if lang != "tr" else "") + ("surum-notlari.html" if l == "tr" else l + "/notes.html")
        langs.append('<a href="%s"%s hreflang="%s" lang="%s">%s</a>' % (href, ' aria-current="true"' if l == lang else "", l, l, NAMES[l]))
    t = T[lang]
    return ('<header class="top"><a class="brand" href="%s"><img src="%sfavicon.png" alt="" width="28" height="28">GTMaps</a>'
            '<nav aria-label="Language">%s</nav></header>' % (home, p, "".join(langs)))


def footer(lang):
    t, p = T[lang], prefix(lang)
    notes = "notes.html" if lang != "tr" else "surum-notlari.html"
    return ('<footer><p><a href="%sprivacy.html">%s</a> · <a href="%s">%s</a> · <a href="%s">%s</a></p><small>%s</small></footer></body></html>'
            % (p, e(t["privacy"]), EULA, e(t["terms"]), notes if lang != "tr" else "surum-notlari.html", e(t["notes"]), e(t["attrib"])))


def index(lang):
    t, p = T[lang], prefix(lang)
    s = head(lang, t["title"], t["desc"], "index") + "<body>" + nav(lang, "index")
    chips = "".join("<li>%s</li>" % e(c) for c in t["chips"])
    s += ('<section class="hero" style="--sahne:url(%simg/sahne.jpg)"><div class="hero-in"><div class="hero-text"><span class="tag">GTMaps</span>'
          '<h1>%s</h1><p class="lead">%s</p><p class="badge">%s</p><ul class="chips">%s</ul></div>'
          '<figure class="phone hero-phone"><img src="%simg/ekran/%s/surus-gece.jpg" alt="%s" width="660" height="1434"></figure></div></section>'
          % (p, e(t["h1"]), e(t["lead"]), e(t["badge"]), chips, p, lang, e(t["shot_caps"][0])))
    cards = ""
    for f in t["feats"]:
        pill = '<span class="pill">%s</span>' % e(f[2]) if len(f) > 2 else ""
        cards += "<article><h3>%s %s</h3><p>%s</p></article>" % (e(f[0]), pill, e(f[1]))
    s += '<main><section><h2>%s</h2><div class="grid">%s</div></section>' % (e(t["feat_h"]), cards)
    figs = "".join('<figure><div class="phone"><img src="%simg/ekran/%s/%s.jpg" alt="%s" loading="lazy" width="660" height="1434"></div><figcaption>%s</figcaption></figure>'
                   % (p, lang, n, e(c), e(c)) for n, c in zip(SHOTS, t["shot_caps"]))
    s += '<section><h2>%s</h2><div class="shots">%s</div></section>' % (e(t["shots_h"]), figs)
    free = "".join("<li>%s</li>" % e(x) for x in t["free"])
    prem = "".join("<li>%s</li>" % e(x) for x in t["prem"])
    s += ('<section class="plans"><h2>%s</h2><div class="two"><div class="plan"><h3>%s</h3><ul>%s</ul></div>'
          '<div class="plan hot"><h3>%s</h3><ul>%s</ul></div></div><p class="note">%s</p></section>'
          % (e(t["prem_h"]), e(t["free_h"]), free, e(t["prem_t"]), prem, e(t["prem_note"])))
    faq = "".join("<p><b>%s</b> %s</p>" % (e(q), e(a)) for q, a in t["faq"])
    s += '<section id="destek"><h2>%s</h2><p>%s</p><h3>%s</h3>%s</section></main>' % (e(t["sup_h"]), t["sup"], e(t["faq_h"]), faq)
    return s + footer(lang)


def notes(lang):
    t = T[lang]
    s = head(lang, "GTMaps · " + t["notes_h"], t["notes_lead"], "notes") + "<body>" + nav(lang, "notes")
    s += '<main class="narrow"><h1>%s</h1><p class="lead">%s</p>' % (e(t["notes_h"]), e(t["notes_lead"]))
    for ver, date, items in SURUMLER:
        when = date or t["released"]
        li = "".join("<li>%s</li>" % e(x) for x in items[lang])
        label = t["first"] if ver == "1.0" else ""
        s += '<article class="rel"><h2>%s <span class="pill">%s</span></h2><p class="when">%s</p><ul>%s</ul></article>' % (e(ver), e(label), e(when), li)
    s += "</main>"
    return s + footer(lang)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    for lang in LANGS:
        d = here if lang == "tr" else os.path.join(here, lang)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(index(lang))
        open(os.path.join(d, "surum-notlari.html" if lang == "tr" else "notes.html"), "w", encoding="utf-8").write(notes(lang))
    print("tamam")


if __name__ == "__main__":
    main()
