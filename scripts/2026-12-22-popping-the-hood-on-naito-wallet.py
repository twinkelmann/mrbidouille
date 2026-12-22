"""Diagrams of the article "Popping the hood on naito Wallet", in English and French.

Run from anywhere: python3 scripts/2026-12-22-popping-the-hood-on-naito-wallet.py
"""

from diagrams import BG, DARK_MAGENTA, LINE, MAGENTA, MUTED, PINK, SAFE, TEXT, arrow, path_arrow, rect, render, set_language, text

FOLDER = '2026-12-22-popping-the-hood-on-naito-wallet'

# French text of every label, keyed by its English text
FR = {
    'Your device': 'Votre appareil',
    'Our server': 'Notre serveur',
    'Your password': 'Votre mot de passe',
    'Slow, memory-hungry derivation': 'Dérivation lente et gourmande',
    'makes one secret, split in half': 'crée un secret, coupé en deux',
    'Master key': 'Clé maîtresse',
    'never leaves your device': 'ne quitte jamais l\'appareil',
    'Auth key': 'Clé d\'auth',
    'sent at every login': 'envoyée à chaque connexion',
    'Encryption keys': 'Clés de chiffrement',
    'Signing keys': 'Clés de signature',
    'Known users key': 'Clé des utilisateurs connus',
    'Stores a hash': 'Stocke un hash',
    'of the auth key': 'de la clé d\'auth',
    'Knows it\'s you.': 'Sait que c\'est vous.',
    'Can\'t open any': 'Ne peut ouvrir aucune',
    'of your data.': 'de vos données.',
    'Our threat model': 'Notre modèle de menace',
    'server compromised from the start': 'serveur compromis dès le départ',
    'A more common one, like Filen\'s': 'Un plus courant, comme Filen',
    'database stolen after the change': 'base volée après le changement',
    'leak': 'fuite',
    'change': 'changement',
    'key stolen': 'clé volée',
    're-encrypts everything': 'rechiffre tout',
    'key chaining': 'chaînage de clés',
    'no history on the server': 'pas d\'historique sur le serveur',
    'They can read it': 'Lisible',
    'They can\'t': 'Illisible',
    'Each square is your data, written over time →': 'Chaque carré, ce sont vos données au fil du temps →',
    'App pages (Nuxt)': 'Pages de l\'app (Nuxt)',
    'live queries': 'requêtes en direct',
    'PGlite: Postgres in WASM': 'PGlite : Postgres en WASM',
    'last-write-wins triggers': 'triggers last-write-wins',
    'Sync engine': 'Moteur de synchro',
    'encrypts and decrypts each row': 'chiffre et déchiffre chaque ligne',
    'encrypted rows': 'lignes chiffrées',
    'Your other devices, and': 'Vos autres appareils, et',
    'the people you share with': 'les personnes avec qui vous partagez',
    'same last-write-wins triggers': 'mêmes triggers last-write-wins',
    'checks access, pushes changes': 'vérifie l\'accès, diffuse les modifs',
    'Before': 'Avant',
    'Result': 'Résultat',
    'Phone': 'Natel',
    'offline until 10:10': 'en ligne à 10:10',
    'Laptop': 'Ordi',
    'online': 'en ligne',
    'synced': 'synchronisé',
    'date edited': 'date modifiée',
    'still offline': 'hors ligne',
    'waiting to upload': 'en attente d\'envoi',
    'amount edited': 'montant modifié',
    '3 Dec': '3 déc.',
    '17 Dec': '17 déc.',
    '12.50 · 17 Dec': '12.50 · 17 déc.',
    '30.00 · 3 Dec': '30.00 · 3 déc.',
    'phone, 10:00': 'natel, 10:00',
    'laptop, 10:05': 'ordi, 10:05',
    'newest': 'la plus récente',
    'wins': 'gagne',
    '17 Dec is lost': 'le 17 déc. est perdu',
    'unchanged': 'inchangé',
    'If both had been online, the date edit would have synced in less than a second,': 'Si les deux avaient été en ligne, la date se serait synchronisée en moins d\'une seconde,',
    'and the amount edit would have built on top of it. Nothing would be lost.': 'et le montant aurait été modifié par-dessus. Rien ne serait perdu.',
}


def draw(lang):
    # 1. From your password to your keys
    b = []
    b.append(rect(20, 20, 640, 520, fill='none', dash=True, rx=16))
    b.append(text(44, 60, 'Your device', 24, MUTED, 'start', True))
    b.append(rect(700, 20, 280, 520, fill='none', dash=True, rx=16))
    b.append(text(724, 60, 'Our server', 24, MUTED, 'start', True))

    b.append(rect(220, 84, 240, 56, fill=DARK_MAGENTA, stroke=PINK, rx=28))
    b.append(text(340, 120, 'Your password', 24, TEXT, bold=True))
    b.append(arrow(340, 140, 340, 178))
    b.append(rect(140, 180, 400, 84))
    b.append(text(340, 214, 'Slow, memory-hungry derivation', 22, TEXT, bold=True))
    b.append(text(340, 244, 'makes one secret, split in half', 19, MUTED))
    b.append(arrow(290, 264, 200, 322))
    b.append(arrow(390, 264, 480, 322))

    b.append(rect(50, 324, 290, 84, stroke=PINK))
    b.append(text(195, 358, 'Master key', 24, TEXT, bold=True))
    b.append(text(195, 388, 'never leaves your device', 18, PINK))
    b.append(rect(370, 324, 270, 84))
    b.append(text(505, 358, 'Auth key', 24, TEXT, bold=True))
    b.append(text(505, 388, 'sent at every login', 18, MUTED))

    b.append(arrow(195, 408, 195, 436))
    b.append(rect(50, 438, 290, 88))
    b.append(text(195, 466, 'Encryption keys', 20, TEXT))
    b.append(text(195, 492, 'Signing keys', 20, TEXT))
    b.append(text(195, 518, 'Known users key', 20, TEXT))

    b.append(arrow(640, 366, 718, 366))
    b.append(rect(720, 324, 240, 84))
    b.append(text(840, 358, 'Stores a hash', 22, TEXT, bold=True))
    b.append(text(840, 388, 'of the auth key', 20, MUTED))
    b.append(text(840, 456, 'Knows it\'s you.', 20, MUTED))
    b.append(text(840, 484, 'Can\'t open any', 20, MUTED))
    b.append(text(840, 510, 'of your data.', 20, MUTED))
    render(FOLDER, 'key-derivation', 1000, 560, ''.join(b), lang)


    # 2. What someone holding your old password can read
    def timeline(x0, cy, readable, markers):
        out = []
        for i in range(12):
            x = x0 + i * 26
            fill = MAGENTA if i in readable else SAFE
            out.append(f'<rect x="{x}" y="{cy - 17}" width="20" height="34" rx="4" fill="{fill}"/>')
        for index, label in markers:
            x = x0 + index * 26 - 3
            out.append(f'<line x1="{x}" y1="{cy - 30}" x2="{x}" y2="{cy + 26}" stroke="{TEXT}" stroke-width="2"/>')
            out.append(text(x, cy - 38, label, 16, TEXT))
        return ''.join(out)


    b = []
    b.append(text(455, 56, 'Our threat model', 22, TEXT, bold=True))
    b.append(text(455, 84, 'server compromised from the start', 18, MUTED))
    b.append(text(805, 56, 'A more common one, like Filen\'s', 22, TEXT, bold=True))
    b.append(text(805, 84, 'database stolen after the change', 18, MUTED))
    change = [(4, 'leak'), (8, 'change')]
    rows = [
        (190, 'naito Wallet', 're-encrypts everything', list(range(8)), []),
        (320, 'Filen', 'key chaining', list(range(8)), list(range(8))),
    ]
    for cy, title, sub, a, bb in rows:
        b.append(text(30, cy - 4, title, 24, TEXT, 'start', True))
        b.append(text(30, cy + 24, sub, 18, MUTED, 'start'))
        b.append(timeline(302, cy, a, change))
        b.append(timeline(652, cy, bb, change))
    b.append(f'<line x1="30" y1="255" x2="970" y2="255" stroke="#333" stroke-width="2"/>')
    b.append(f'<line x1="30" y1="385" x2="970" y2="385" stroke="#333" stroke-width="2"/>')
    b.append(text(30, 446, 'Signal', 24, TEXT, 'start', True))
    b.append(text(30, 474, 'no history on the server', 18, MUTED, 'start'))
    b.append(timeline(477, 450, [4, 5], [(5, 'key stolen')]))
    b.append(f'<rect x="30" y="532" width="24" height="24" rx="4" fill="{MAGENTA}"/>')
    b.append(text(64, 551, 'They can read it', 20, TEXT, 'start'))
    b.append(f'<rect x="250" y="532" width="24" height="24" rx="4" fill="{SAFE}"/>')
    b.append(text(284, 551, 'They can\'t', 20, TEXT, 'start'))
    b.append(text(970, 551, 'Each square is your data, written over time →', 20, MUTED, 'end'))
    render(FOLDER, 'old-password', 1000, 580, ''.join(b), lang)


    # 3. The sync stack
    b = []
    b.append(rect(20, 20, 400, 430, fill='none', dash=True, rx=16))
    b.append(text(44, 60, 'Your device', 24, MUTED, 'start', True))
    b.append(rect(50, 84, 340, 66))
    b.append(text(220, 125, 'App pages (Nuxt)', 22, TEXT, bold=True))
    b.append(arrow(220, 152, 220, 190, both=True))
    b.append(text(236, 177, 'live queries', 18, MUTED, 'start'))
    b.append(rect(50, 192, 340, 96, stroke=PINK))
    b.append(text(220, 230, 'PGlite: Postgres in WASM', 22, TEXT, bold=True))
    b.append(text(220, 264, 'last-write-wins triggers', 19, PINK))
    b.append(arrow(220, 290, 220, 328, both=True))
    b.append(text(236, 315, 'live queries', 18, MUTED, 'start'))
    b.append(rect(50, 330, 340, 96))
    b.append(text(220, 368, 'Sync engine', 22, TEXT, bold=True))
    b.append(text(220, 402, 'encrypts and decrypts each row', 18, MUTED))

    b.append(arrow(392, 378, 608, 378, both=True))
    b.append(text(500, 360, 'encrypted rows', 18, MUTED))
    b.append(text(500, 408, 'WebSocket', 18, MUTED))

    b.append(rect(580, 20, 400, 110, fill='none', dash=True, rx=16))
    b.append(text(780, 66, 'Your other devices, and', 20, MUTED))
    b.append(text(780, 94, 'the people you share with', 20, MUTED))
    b.append(rect(580, 160, 400, 290, fill='none', dash=True, rx=16))
    b.append(text(604, 198, 'Our server', 24, MUTED, 'start', True))
    b.append(rect(610, 214, 340, 86, stroke=PINK))
    b.append(text(780, 250, 'PostgreSQL', 22, TEXT, bold=True))
    b.append(text(780, 282, 'same last-write-wins triggers', 19, PINK))
    b.append(arrow(780, 302, 780, 334, both=True))
    b.append(text(796, 324, 'NOTIFY', 18, MUTED, 'start'))
    b.append(rect(610, 336, 340, 90))
    b.append(text(780, 372, 'Encore (TypeScript)', 22, TEXT, bold=True))
    b.append(text(780, 404, 'checks access, pushes changes', 18, MUTED))
    b.append(path_arrow([(952, 381), (1005, 381), (1005, 75), (984, 75)]))
    render(FOLDER, 'sync-stack', 1030, 470, ''.join(b), lang)


    # 4. Last write wins, per row
    def card(cx, cy, amount, date, note, stroke=LINE, amount_fill=TEXT, date_fill=TEXT, note_fill=MUTED, dash=False):
        out = [rect(cx - 85, cy - 50, 170, 100, stroke=stroke, dash=dash)]
        out.append(text(cx, cy - 16, amount, 24, amount_fill, bold=True))
        out.append(text(cx, cy + 12, date, 20, date_fill))
        out.append(text(cx, cy + 38, note, 16, note_fill))
        return ''.join(out)


    def version(cx, cy, row, who, stroke, opacity):
        out = [f'<g opacity="{opacity}">', rect(cx - 95, cy - 32, 190, 64, stroke=stroke, rx=10)]
        out.append(text(cx, cy - 4, row, 20, TEXT, bold=True))
        out.append(text(cx, cy + 20, who, 16, MUTED))
        out.append('</g>')
        return ''.join(out)


    b = []
    phone, laptop = 170, 340
    cols = [290, 500, 710, 940, 1185]
    for x, label in zip(cols, ['Before', '10:00', '10:05', '10:10', 'Result']):
        b.append(text(x, 56, label, 24, MUTED, bold=True))
        b.append(f'<line x1="{x}" y1="76" x2="{x}" y2="420" stroke="#333" stroke-width="2" stroke-dasharray="6 8"/>')
    b.append(text(30, phone - 4, 'Phone', 24, TEXT, 'start', True))
    b.append(text(30, phone + 24, 'offline until 10:10', 18, MUTED, 'start'))
    b.append(text(30, laptop - 4, 'Laptop', 24, TEXT, 'start', True))
    b.append(text(30, laptop + 24, 'online', 18, MUTED, 'start'))

    b.append(card(290, phone, '12.50', '3 Dec', 'synced'))
    b.append(card(500, phone, '12.50', '17 Dec', 'date edited', stroke=PINK, date_fill=PINK))
    b.append(card(710, phone, '…', 'still offline', 'waiting to upload', dash=True, amount_fill=MUTED, date_fill=MUTED))
    b.append(card(290, laptop, '12.50', '3 Dec', 'synced'))
    b.append(card(710, laptop, '30.00', '3 Dec', 'amount edited', stroke=PINK, amount_fill=PINK))

    # Both versions of the row meet when the phone comes back online
    b.append(rect(830, 100, 220, 310, fill=BG, stroke=LINE))
    b.append(arrow(797, phone, 838, phone))
    b.append(arrow(797, laptop, 838, laptop))
    b.append(version(940, phone, '12.50 · 17 Dec', 'phone, 10:00', LINE, 0.45))
    b.append(version(940, laptop, '30.00 · 3 Dec', 'laptop, 10:05', PINK, 1))
    b.append(text(940, 250, 'newest', 20, PINK, bold=True))
    b.append(text(940, 274, 'wins', 20, PINK, bold=True))
    b.append(arrow(1052, 255, 1096, phone + 20))
    b.append(arrow(1052, 255, 1096, laptop - 20))

    b.append(card(1185, phone, '30.00', '3 Dec', '17 Dec is lost', note_fill=PINK))
    b.append(card(1185, laptop, '30.00', '3 Dec', 'unchanged'))

    b.append(text(650, 470, 'If both had been online, the date edit would have synced in less than a second,', 21, TEXT))
    b.append(text(650, 502, 'and the amount edit would have built on top of it. Nothing would be lost.', 21, TEXT))
    render(FOLDER, 'last-write-wins', 1300, 530, ''.join(b), lang)


for lang, translation in [('en', {}), ('fr', FR)]:
    set_language(translation)
    draw(lang)
