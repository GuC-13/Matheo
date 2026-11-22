from matheo_stil import *

META = {
    "id": "quader-volumen-wuerfel",
    "titel": "Volumen des Quaders – mit Würfeln füllen",
    "lernziele": ["M1K9-9b-2", "M1K9-9b-3"],
    "uebungen": ["9b-vol-quader", "9b-vol", "3c-box"],
    "kernidee": "Das Volumen zählt, wie viele 1-cm³-Würfel in den Quader passen: zuerst eine Schicht (Länge · Breite), "
                "dann so viele Schichten, wie der Quader hoch ist.",
    "merksatz": "Volumen Quader = Länge · Breite · Höhe. Bei Würfeln: Kante · Kante · Kante.",
}

S = 1.0                         # Kantenlänge eines Würfels im Bild
D = np.array([0.5, 0.35, 0])    # Schrägbild: eine Einheit nach hinten
O = V(-5.6, -2.1)               # vordere linke untere Ecke


def p(x, y, z):
    return O + V(x * S, z * S) + D * y


def wuerfel(x, y, z, farbe=BLAU):
    vorne = Polygon(p(x, y, z), p(x + 1, y, z), p(x + 1, y, z + 1), p(x, y, z + 1))
    oben = Polygon(p(x, y, z + 1), p(x + 1, y, z + 1), p(x + 1, y + 1, z + 1), p(x, y + 1, z + 1))
    rechts = Polygon(p(x + 1, y, z), p(x + 1, y + 1, z), p(x + 1, y + 1, z + 1), p(x + 1, y, z + 1))
    g = VGroup(vorne, oben, rechts)
    for f, k in ((vorne, 0.55), (oben, 0.35), (rechts, 0.8)):
        f.set_stroke(TINTE, 2).set_fill(interpolate_color(ManimColor(farbe), ManimColor(PAPIER), 1 - k), 1)
    return g


def schicht(z, farbe):
    g = VGroup(*[wuerfel(x, y, z, farbe) for y in (2, 1, 0) for x in range(4)])
    for k, w in enumerate(g):
        w.set_z_index(z * 100 + k)          # hintere/untere Würfel zuerst zeichnen
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel passt in einen Quader?")
        X = 3.4

        # 1 – ein Würfel
        w1 = wuerfel(0, 0, 0, BLAU)
        cm3 = Text("1 cm³", font_size=26).move_to(p(0.5, 0, 0) + V(0, -0.4))
        self.schritt("Wir füllen einen Quader mit kleinen Würfeln. Jeder Würfel ist 1 cm³.")
        self.play(FadeIn(w1, scale=1.3), FadeIn(cm3))
        self.pause(2.5)

        # 2 – unterste Schicht
        s0 = schicht(0, BLAU)
        self.schritt("Schritt 1: Die unterste Schicht legen. 4 Würfel lang und 3 Würfel breit.")
        self.play(FadeOut(cm3))
        self.remove(w1)
        self.add(s0[8])
        self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.3) for k, w in enumerate(s0) if k != 8], lag_ratio=0.12), run_time=2.2)
        la = formel(r"4\ \text{cm}", 30).move_to(p(2, 0, 0) + V(0, -0.35))
        br = formel(r"3\ \text{cm}", 30).move_to(p(4, 1.5, 0) + V(0.55, -0.15))
        self.play(FadeIn(la), FadeIn(br))
        self.pause(2.0)

        # 3 – eine Schicht zählen
        z1 = formel(r"4 \cdot 3 = 12", 44).move_to(V(X, 1.9))
        t1 = Text("Würfel in einer Schicht", font_size=24, color=BLAU).next_to(z1, DOWN, buff=0.2)
        self.schritt("In einer Schicht liegen 3 Reihen mit je 4 Würfeln: 4 · 3 = 12 Würfel.")
        self.play(TransformFromCopy(VGroup(la, br), z1))
        self.play(FadeIn(t1))
        self.pause(2.5)

        # 4 – stapeln
        s1 = schicht(1, GRUEN)
        ho = formel(r"2\ \text{cm}", 30).move_to(p(0, 0, 1) + V(-0.6, 0))
        self.schritt("Schritt 2: Schichten stapeln. Der Quader ist 2 Würfel hoch, also 2 Schichten.")
        self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.5) for w in s1], lag_ratio=0.08), run_time=2.0)
        self.play(FadeIn(ho))
        self.pause(2.0)

        # 5 – alles zusammen
        z2 = formel(r"12 \cdot 2 = 24", 44).move_to(V(X, 0.3))
        t2 = formel(r"V = 24\ \text{cm}^3", 44, color=ROT).move_to(V(X, -0.7))
        self.schritt("2 Schichten mit je 12 Würfeln: 12 · 2 = 24. Das Volumen ist 24 cm³.")
        self.play(Write(z2))
        self.play(Write(t2))
        self.pause(2.5)

        # 6 – Formel
        f = formel(r"V = \text{Länge} \cdot \text{Breite} \cdot \text{Höhe}", 38).move_to(V(X, -1.9))
        self.schritt("Kurz gesagt: Länge mal Breite mal Höhe. Hier 4 · 3 · 2 = 24.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
