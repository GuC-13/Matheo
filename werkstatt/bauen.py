#!/usr/bin/env python3
"""Rendert einen Matheo-Clip und trägt ihn in die Datenbank (daten/katalog.json) ein.

    python3 werkstatt/bauen.py werkstatt/szenen/<datei>.py            # fertig rendern + eintragen
    python3 werkstatt/bauen.py werkstatt/szenen/<datei>.py --entwurf  # schnell, klein, NICHT eintragen
    python3 werkstatt/bauen.py --pruefen                              # Katalog auf Lücken prüfen
    python3 werkstatt/bauen.py --meta                                 # Titel/Texte/Übungen aus META übernehmen, ohne neu zu rendern

Jede Szenendatei hat oben ein Dictionary META (siehe szenen/_vorlage.py) und genau
eine Klasse «Clip(MatheoSzene)». Ergebnis: clips/<id>.mp4, clips/<id>.jpg und
Prüfbilder (ein Standbild pro Schritt) im Ordner, den das Skript am Ende nennt.
"""
import ast, datetime, fcntl, json, os, re, subprocess, sys, tempfile, time

HIER = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HIER)
KATALOG = os.path.join(APP, 'daten', 'katalog.json')
ENV = os.path.expanduser('~/.matheo/env/bin')
PFLICHT = ('id', 'titel', 'lernziele', 'kernidee')


def lies_meta(pfad):
    baum = ast.parse(open(pfad, encoding='utf-8').read())
    for knoten in baum.body:
        if isinstance(knoten, ast.Assign) and getattr(knoten.targets[0], 'id', '') == 'META':
            return ast.literal_eval(knoten.value)
    sys.exit('Kein META-Dictionary in ' + pfad)


def lade_katalog():
    return json.load(open(KATALOG, encoding='utf-8'))


def alle_lernziele(kat):
    return {z['id']: z['text'] for th in kat['themen'] for t in th['teile'] for z in t['lernziele']}


def pruefen():
    kat = lade_katalog()
    lz = alle_lernziele(kat)
    belegt, fehler = set(), 0
    for c in kat['clips']:
        for d in (c['datei'], c['poster']):
            if not os.path.exists(os.path.join(APP, d)):
                print('FEHLT:', d); fehler += 1
        for z in c['lernziele']:
            if z not in lz:
                print(f"Clip {c['id']}: unbekanntes Lernziel {z}"); fehler += 1
            belegt.add(z)
    md = os.path.join(APP, '..', 'mathe-duell-app', 'index.html')
    if os.path.exists(md):
        ex = set(re.findall(r'\bex\(\s*"([^"]+)"', open(md, encoding='utf-8').read()))
        for c in kat['clips']:
            for u in c.get('uebungen', []):
                if u not in ex:
                    print(f"Clip {c['id']}: Mathe-Duell-Übung «{u}» gibt es nicht"); fehler += 1
    print(f"{len(kat['clips'])} Clips · {len(belegt)} von {len(lz)} Lernzielen haben einen Clip · {fehler} Fehler")
    for th in kat['themen']:
        n = sum(len(t['lernziele']) for t in th['teile'])
        m = sum(1 for t in th['teile'] for z in t['lernziele'] if z['id'] in belegt)
        print(f"  {th['id']:6} {m:2}/{n:2}  {th['titel']}")
    sys.exit(1 if fehler else 0)


def meta_uebernehmen():
    """Textfelder und Mathe-Duell-Übungen aus allen Szenen in den Katalog übernehmen (kein Rendern)."""
    kat = lade_katalog()
    nach_id = {c['id']: c for c in kat['clips']}
    ordner = os.path.join(HIER, 'szenen')
    for f in sorted(os.listdir(ordner)):
        if not f.endswith('.py') or f.startswith('_'):
            continue
        meta = lies_meta(os.path.join(ordner, f))
        c = nach_id.get(meta['id'])
        if not c:
            print('noch nicht gebaut:', f); continue
        if os.path.basename(c['quelle']) != f:      # ältere Szene mit derselben ID darf den Clip nicht überschreiben
            print(f"übergangen: {f} (Clip {c['id']} stammt aus {os.path.basename(c['quelle'])})"); continue
        for feld in ('titel', 'kernidee', 'merksatz', 'uebungen'):
            c[feld] = meta.get(feld, [] if feld == 'uebungen' else '')
    json.dump(kat, open(KATALOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ohne = [c['id'] for c in kat['clips'] if not c.get('uebungen')]
    print(f"{len(kat['clips'])} Clips aktualisiert · ohne Mathe-Duell-Übung: {', '.join(ohne) or 'keiner'}")


def main():
    if '--pruefen' in sys.argv:
        pruefen()
    if '--meta' in sys.argv:
        return meta_uebernehmen()
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1:
        sys.exit(__doc__)
    entwurf = '--entwurf' in sys.argv
    szene = os.path.abspath(args[0])
    meta = lies_meta(szene)
    for f in PFLICHT:
        if not meta.get(f):
            sys.exit(f'META: Feld «{f}» fehlt')
    if not re.fullmatch(r'[a-z0-9-]+', meta['id']):
        sys.exit('META id: nur Kleinbuchstaben, Ziffern und Bindestrich')
    kat = lade_katalog()
    lz = alle_lernziele(kat)
    for z in meta['lernziele']:
        if z not in lz:
            sys.exit(f'Unbekanntes Lernziel {z} – IDs stehen in daten/katalog.json')
    if not os.path.exists(os.path.join(ENV, 'manim')):
        sys.exit('Manim fehlt (~/.matheo/env). Installation siehe Skill matheo-clip, Abschnitt «Einrichtung».')

    tmp = tempfile.mkdtemp(prefix='matheo-')
    marken = os.path.join(tmp, 'schritte.json')
    env = dict(os.environ, MATHEO_SCHRITTE=marken, PYTHONPATH=HIER,
               PATH=ENV + ':/Library/TeX/texbin:' + os.environ.get('PATH', ''))
    aufl = ['--resolution', '854,480', '--fps', '15'] if entwurf else ['--resolution', '1280,720', '--fps', '30']
    r = subprocess.run([os.path.join(ENV, 'manim'), 'render', *aufl, '--format', 'mp4', '--media_dir', tmp,
                        '--disable_caching', '-v', 'WARNING', '--progress_bar', 'none', '-o', 'roh', szene, 'Clip'], env=env, cwd=HIER)
    if r.returncode:
        sys.exit('Rendern fehlgeschlagen.')
    roh = next(os.path.join(w, f) for w, _, fs in os.walk(tmp) for f in fs if f == 'roh.mp4')
    info = json.load(open(marken, encoding='utf-8'))

    # Prüfbilder: Ende jedes Schritts (kurz vor dem nächsten) + Schlussbild
    bilder = os.path.join(tmp, 'pruefbilder'); os.makedirs(bilder)
    enden = [s['t'] for s in info['schritte'][1:]] + [info['dauer']]
    ff = os.path.join(ENV, 'ffmpeg')
    for i, t in enumerate(enden, 1):
        subprocess.run([ff, '-v', 'error', '-y', '-ss', str(max(0, t - 0.15)), '-i', roh, '-frames:v', '1',
                        '-vf', 'scale=854:-2', os.path.join(bilder, f'schritt{i:02d}.png')])
    zeilen = (len(enden) + 1) // 2
    subprocess.run([ff, '-v', 'error', '-y', '-framerate', '1', '-i', os.path.join(bilder, 'schritt%02d.png'),
                    '-vf', f'scale=640:-2,tile=2x{zeilen}:padding=6:color=gray', '-frames:v', '1',
                    os.path.join(bilder, 'uebersicht.png')])
    print('\nSchritte:')
    for s in info['schritte']:
        print(f"  {s['t']:6.2f}s  {s['text']}")
    print(f"Dauer {info['dauer']} s · Prüfbilder: {bilder}/uebersicht.png")
    if entwurf:
        print('Entwurf – nichts eingetragen. Video:', roh)
        return

    os.makedirs(os.path.join(APP, 'clips'), exist_ok=True)
    mp4, jpg = f"clips/{meta['id']}.mp4", f"clips/{meta['id']}.jpg"
    subprocess.run([ff, '-v', 'error', '-y', '-i', roh, '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '24',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(APP, mp4)], check=True)
    t_poster = meta.get('poster_t', info['dauer'] - 0.2)
    subprocess.run([ff, '-v', 'error', '-y', '-ss', str(t_poster), '-i', roh, '-frames:v', '1', '-vf', 'scale=640:-2',
                    '-q:v', '4', os.path.join(APP, jpg)], check=True)
    eintrag = {'id': meta['id'], 'titel': meta['titel'], 'lernziele': meta['lernziele'], 'kernidee': meta['kernidee'],
               'merksatz': meta.get('merksatz', ''), 'uebungen': meta.get('uebungen', []), 'dauer': info['dauer'], 'schritte': info['schritte'],
               'datei': mp4, 'poster': jpg, 'quelle': 'werkstatt/szenen/' + os.path.basename(szene),
               'stand': datetime.date.today().isoformat(), 'rev': int(time.time())}
    # Katalog erst jetzt frisch lesen und sperren – so können mehrere Clips gleichzeitig gerendert werden
    with open(os.path.join(tempfile.gettempdir(), 'matheo-katalog.lock'), 'w') as sperre:
        fcntl.flock(sperre, fcntl.LOCK_EX)
        kat = lade_katalog()
        ids = [c['id'] for c in kat['clips']]
        if meta['id'] in ids:
            kat['clips'][ids.index(meta['id'])] = eintrag      # Reihenfolge bleibt
        else:
            kat['clips'].append(eintrag)
        with open(KATALOG, 'w', encoding='utf-8') as f:
            json.dump(kat, f, ensure_ascii=False, indent=1)
    kb = os.path.getsize(os.path.join(APP, mp4)) // 1024
    print(f"Eingetragen: {meta['id']} · {mp4} ({kb} KB) · {len(kat['clips'])} Clips im Katalog")


if __name__ == '__main__':
    main()
