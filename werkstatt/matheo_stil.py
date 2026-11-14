"""Gemeinsamer Stil für alle Matheo-Clips (Manim Community ≥ 0.19).

Jede Szene erbt von MatheoSzene und benutzt:
    self.titel("…")            Überschrift oben (bleibt stehen)
    self.schritt("…")          Untertitel unten wechseln + Schrittmarke für die App setzen
    self.merksatz(mobjekt)     Schlussbild: Merksatz im Rahmen
    self.pause(sek)            Lesezeit

Bildfläche: 14.2 breit × 8 hoch. Titel bei y ≈ 3.4, Untertitel bei y ≈ −3.4,
freie Bühne dazwischen: y von −2.7 bis 2.8.
"""
import json
import os

from manim import *

PAPIER = "#FBF8F1"
TINTE = "#1F2A44"
BLAU = "#2F6FDE"
ROT = "#E4572E"
GRUEN = "#2E9E6B"
GELB = "#F2B134"
VIOLETT = "#7A5CC9"
GRAU = "#8A93A6"
SCHRIFT = "Avenir Next"

config.background_color = PAPIER
Text.set_default(font=SCHRIFT, color=TINTE)
MathTex.set_default(color=TINTE)
Tex.set_default(color=TINTE)
Line.set_default(color=TINTE)


def flaeche(punkte, farbe, deckkraft=0.55, rand=TINTE, randbreite=3):
    """Gefülltes Vieleck aus einer Punktliste [(x, y), …]."""
    return Polygon(*[np.array([p[0], p[1], 0.0]) for p in punkte],
                   color=rand, stroke_width=randbreite, fill_color=farbe, fill_opacity=deckkraft)


def formel(tex, groesse=48, **kw):
    return MathTex(tex, font_size=groesse, **kw)


class MatheoSzene(Scene):
    def setup(self):
        self._schritte = []
        self._untertitel = None

    # ---------------------------------------------------------------- Texte
    def titel(self, text):
        t = Text(text, font_size=34, weight=BOLD).to_edge(UP, buff=0.35)
        self.play(FadeIn(t, shift=DOWN * 0.2), run_time=0.6)
        return t

    def schritt(self, text, lesezeit=None):
        """Neuer Untertitel. Die Startzeit wird als Schrittmarke gespeichert
        (die App zeigt die Schritte neben dem Video und kann dorthin springen)."""
        self._schritte.append({"t": round(float(self.time), 2), "text": text})
        neu = Text(text, font_size=28)
        if neu.width > 13.2:
            neu.scale_to_fit_width(13.2)
        neu.to_edge(DOWN, buff=0.4)
        if self._untertitel is None:
            self.play(FadeIn(neu), run_time=0.4)
        else:
            self.play(FadeOut(self._untertitel), FadeIn(neu), run_time=0.4)
        self._untertitel = neu
        if lesezeit:
            self.wait(lesezeit)

    def pause(self, sek=1.5):
        self.wait(sek)

    def merksatz(self, inhalt, farbe=BLAU):
        rahmen = SurroundingRectangle(inhalt, color=farbe, buff=0.3, corner_radius=0.15, stroke_width=5)
        self.play(Create(rahmen), run_time=0.8)
        return rahmen

    # ------------------------------------------------------------ Abschluss
    def tear_down(self):
        ziel = os.environ.get("MATHEO_SCHRITTE")
        if ziel:
            with open(ziel, "w", encoding="utf-8") as f:
                json.dump({"dauer": round(float(self.time), 2), "schritte": self._schritte}, f, ensure_ascii=False)
        super().tear_down()


# ------------------------------------------------------------------ Geometrie-Helfer
def V(x, y):
    """Bildpunkt aus zwei Koordinaten."""
    return np.array([float(x), float(y), 0.0])


def _einheit(v):
    return v / np.linalg.norm(v)


def rechter_winkel(scheitel, p1, p2, groesse=0.3, farbe=TINTE, breite=3):
    """Winkelzeichen bei «scheitel» zwischen den Richtungen nach p1 und p2 (auch im Schrägbild)."""
    s = np.array(scheitel, dtype=float)
    u1, u2 = _einheit(np.array(p1) - s) * groesse, _einheit(np.array(p2) - s) * groesse
    m = VMobject(color=farbe, stroke_width=breite)
    m.set_points_as_corners([s + u1, s + u1 + u2, s + u2])
    return m


def winkelbogen(scheitel, p1, p2, radius=0.6, farbe=ROT, breite=4):
    """Bogen des (kleineren) Winkels bei «scheitel» zwischen den Schenkeln nach p1 und p2."""
    s = np.array(scheitel, dtype=float)
    w1 = np.arctan2(*(np.array(p1) - s)[1::-1])
    w2 = np.arctan2(*(np.array(p2) - s)[1::-1])
    d = (w2 - w1 + PI) % TAU - PI
    return Arc(radius=radius, start_angle=w1, angle=d, arc_center=s, color=farbe, stroke_width=breite)


def winkelmitte(scheitel, p1, p2, abstand=0.9):
    """Punkt auf der Winkelhalbierenden – Platz für die Winkelbeschriftung."""
    s = np.array(scheitel, dtype=float)
    return s + _einheit(_einheit(np.array(p1) - s) + _einheit(np.array(p2) - s)) * abstand


def punkt(p, farbe=TINTE, radius=0.07):
    return Dot(np.array(p, dtype=float), radius=radius, color=farbe)


def kasten(x, y, breite, hoehe, farbe=None, deckkraft=0.6, rand=TINTE, randbreite=3):
    """Rechteck mit linker unterer Ecke (x, y)."""
    r = Rectangle(width=breite, height=hoehe, color=rand, stroke_width=randbreite)
    if farbe is not None:
        r.set_fill(farbe, deckkraft)
    return r.move_to([x + breite / 2, y + hoehe / 2, 0])


def streichen(m, farbe=ROT, breite=6):
    """Schräger Strich durch ein Objekt («falsch»)."""
    return Line(m.get_corner(DL) + V(-0.1, -0.05), m.get_corner(UR) + V(0.1, 0.05), color=farbe, stroke_width=breite)
