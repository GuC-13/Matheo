#!/usr/bin/env python3
"""Liest die Lernziele («Ich kann …») aus den LMVZ-Skripten M1–M3 und schreibt sie
in ../daten/katalog.json. Bestehende Clips bleiben erhalten.

    python3 werkstatt/lernziele_import.py

Lernziel-ID: M<Klasse>K<Kapitel>-<Teilkapitel>-<Nr.>, z. B. M2K2-2a-2.
Die Nummer ist die Reihenfolge im Skript. Wird im Skript ein Lernziel eingefügt
oder verschoben, meldet das Skript Clips, deren Lernziel-Text sich geändert hat.
"""
import glob, json, os, re, subprocess, sys, unicodedata

LMVZ = '/Users/Schule/Desktop/Schule/1 Unterricht/Mathematik/LMVZ/LMVZ Claude'
KATALOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'daten', 'katalog.json')

BEREICHE = [
    {'id': 'zv', 'titel': 'Zahl und Variable'},
    {'id': 'fr', 'titel': 'Form und Raum'},
    {'id': 'gf', 'titel': 'Grössen, Funktionen, Daten und Zufall'},
]
# Kapitel → Bereich (Lehrplan 21). Neue Kapitel hier eintragen.
BEREICH = {
    (1, 1): 'fr', (1, 2): 'zv', (1, 3): 'gf', (1, 4): 'fr', (1, 6): 'zv', (1, 7): 'fr', (1, 8): 'zv', (1, 9): 'fr',
    (2, 1): 'zv', (2, 2): 'fr', (2, 3): 'gf', (2, 4): 'fr', (2, 5): 'gf', (2, 6): 'fr', (2, 7): 'gf', (2, 8): 'fr', (2, 9): 'gf',
    (3, 1): 'gf', (3, 2): 'fr', (3, 3): 'zv', (3, 4): 'gf', (3, 5): 'fr', (3, 6): 'zv', (3, 7): 'zv', (3, 9): 'gf',
}


def lies_themen():
    themen = []
    for jg in (1, 2, 3):
        for f in sorted(glob.glob(f'{LMVZ}/Skript M{jg}/Skript M{jg} K*.docx')):
            name = unicodedata.normalize('NFC', os.path.basename(f))
            m = re.match(r'Skript M(\d) K(\d+) (.+?) \(', name)
            if not m:
                continue
            k, titel = int(m.group(2)), m.group(3)
            txt = subprocess.run(['textutil', '-convert', 'txt', '-stdout', f], capture_output=True, text=True).stdout
            teile, cur, gesehen = [], None, set()
            for l in (z.strip() for z in txt.splitlines()):
                h = re.match(r'^(%d[a-z]) ([A-ZÄÖÜ«].{2,70})$' % k, l)
                if h and h.group(1) not in [t['id'] for t in teile]:
                    cur = {'id': h.group(1), 'titel': h.group(2), 'lernziele': []}
                    teile.append(cur)
                elif l.startswith('Ich kann') and l not in gesehen:
                    gesehen.add(l)
                    if cur is None:
                        cur = {'id': str(k), 'titel': titel, 'lernziele': []}
                        teile.append(cur)
                    cur['lernziele'].append({'id': f"M{jg}K{k}-{cur['id']}-{len(cur['lernziele']) + 1}", 'text': l})
            themen.append({'id': f'M{jg}K{k}', 'klasse': jg, 'kapitel': k, 'titel': titel,
                           'bereich': BEREICH.get((jg, k), 'zv'), 'teile': [t for t in teile if t['lernziele']]})
    return themen


def main():
    alt = json.load(open(KATALOG, encoding='utf-8')) if os.path.exists(KATALOG) else {}
    themen = lies_themen()
    if not themen:
        sys.exit('Keine Skripte gefunden unter ' + LMVZ)
    neu_text = {z['id']: z['text'] for th in themen for t in th['teile'] for z in t['lernziele']}
    alt_text = {z['id']: z['text'] for th in alt.get('themen', []) for t in th['teile'] for z in t['lernziele']}
    for c in alt.get('clips', []):
        for lz in c['lernziele']:
            if lz not in neu_text:
                print(f"ACHTUNG: Clip {c['id']} verweist auf {lz}, das es nicht mehr gibt.")
            elif alt_text.get(lz) and alt_text[lz] != neu_text[lz]:
                print(f"ACHTUNG: Lernziel {lz} hat neuen Text – Zuordnung von Clip {c['id']} prüfen:\n   alt: {alt_text[lz]}\n   neu: {neu_text[lz]}")
    kat = {'schema': 1, 'bereiche': BEREICHE, 'themen': themen, 'clips': alt.get('clips', [])}
    json.dump(kat, open(KATALOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"{len(themen)} Themen, {len(neu_text)} Lernziele, {len(kat['clips'])} Clips → {os.path.normpath(KATALOG)}")


if __name__ == '__main__':
    main()
