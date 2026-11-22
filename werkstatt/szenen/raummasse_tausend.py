from matheo_stil import *

META = {
    "id": "raummasse-mal-tausend",
    "titel": "Raummasse – warum der Schritt ×1000 ist",
    "lernziele": ["M1K3-3c-2"],
    "uebungen": ["3c-vol-units"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Ein Kubikdezimeter besteht aus 10 Schichten zu je 10 · 10 Zentimeterwürfeln, also aus 1000 cm³. "
                "Er fasst genau einen Liter.",
    "merksatz": "Raummasse: Faktor 1000 zwischen benachbarten Einheiten. 1 dm³ = 1 l, 1 cm³ = 1 ml.",
}

Z = 0.34
O = V(-6.3, -2.35)
T = V(0.15, 0.115)               # Tiefe eines Zentimeterwürfels im Schrägbild


def P(x, y, z):
    """Gitterpunkt: x nach rechts, y nach hinten, z nach oben (in cm)."""
    return O + V(x * Z, z * Z) + y * T


def schicht(z, farbe):
    """Eine Schicht aus 10 × 10 Würfeln: Vorderseite mit Häuschen, rechte Seite, Deckfläche."""
    vorn = VGroup(*[Polygon(P(i, 0, z), P(i + 1, 0, z), P(i + 1, 0, z + 1), P(i, 0, z + 1), color=TINTE, stroke_width=1.5,
                            fill_color=farbe, fill_opacity=1) for i in range(10)])
    seite = VGroup(*[Polygon(P(10, j, z), P(10, j + 1, z), P(10, j + 1, z + 1), P(10, j, z + 1), color=TINTE, stroke_width=1.5,
                             fill_color=farbe, fill_opacity=1) for j in range(10)])
    seite.set_fill(interpolate_color(ManimColor(farbe), ManimColor(TINTE), 0.18), 1)
    deckel = Polygon(P(0, 0, z + 1), P(10, 0, z + 1), P(10, 10, z + 1), P(0, 10, z + 1), color=TINTE, stroke_width=1.5,
                     fill_color=interpolate_color(ManimColor(farbe), ManimColor(PAPIER), 0.35), fill_opacity=1)
    return VGroup(deckel, seite, vorn)


def deckgitter(z):
    return VGroup(*[Line(P(i, 0, z), P(i, 10, z), stroke_width=1.5) for i in range(1, 10)],
                  *[Line(P(0, j, z), P(10, j, z), stroke_width=1.5) for j in range(1, 10)])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Raummasse: warum ×1000?")
        X = 3.5

        # 1 — Würfel 1 dm³
        kanten = VGroup(*[Line(P(*a), P(*b), stroke_width=4) for a, b in [
            ((0, 0, 0), (10, 0, 0)), ((10, 0, 0), (10, 0, 10)), ((10, 0, 10), (0, 0, 10)), ((0, 0, 10), (0, 0, 0)),
            ((10, 0, 0), (10, 10, 0)), ((10, 10, 0), (10, 10, 10)), ((10, 10, 10), (10, 0, 10)),
            ((10, 10, 10), (0, 10, 10)), ((0, 10, 10), (0, 0, 10))]])
        l1 = formel(r"1\ \text{dm}", 34).move_to(P(5, 0, 0) + V(0, -0.35))
        l2 = formel(r"1\ \text{dm}", 34).move_to(P(10, 5, 0) + V(0.8, -0.3))
        l3 = formel(r"1\ \text{dm}", 34).move_to(P(10, 10, 5) + V(0.65, 0))
        f0 = formel(r"1\ \text{dm}^3", 56).move_to(V(X, 1.9))
        self.schritt("Ein Würfel mit 1 dm Kantenlänge hat das Volumen 1 dm³.")
        self.play(Create(kanten), run_time=2)
        self.play(Write(l1), Write(l2), Write(l3), Write(f0))
        self.pause(2.5)

        # 2 — unterste Schicht
        s0 = schicht(0, GELB)
        g0 = deckgitter(1)
        f1 = formel(r"1\ \text{Schicht} = 10 \cdot 10 = 100\ \text{cm}^3", 36).move_to(V(X, 0.9))
        self.schritt("1 dm = 10 cm. Die unterste Schicht: 10 Reihen mit je 10 Zentimeterwürfeln.")
        self.play(FadeIn(s0), FadeIn(g0))
        self.add(kanten)
        self.play(Write(f1))
        self.pause(3)

        # 3 — zehn Schichten
        schichten = [s0]
        zaehler = formel("1", 44, color=ROT).move_to(P(0, 0, 0.5) + V(-0.45, 0))
        self.schritt("Der Würfel ist 10 cm hoch. Es passen genau 10 solche Schichten übereinander.")
        self.play(FadeOut(g0), FadeIn(zaehler))
        for z in range(1, 10):
            s = schicht(z, GELB if z % 2 == 0 else "#F7CB6B")
            neu = formel(str(z + 1), 44, color=ROT).move_to(P(0, 0, z + 0.5) + V(-0.45, 0))
            self.play(FadeIn(s, shift=DOWN * 0.3), ReplacementTransform(zaehler, neu), run_time=0.45)
            zaehler = neu
            schichten.append(s)
        g10 = deckgitter(10)
        self.play(FadeIn(g10))
        self.pause(2)

        # 4 — 1000
        f2 = formel(r"10 \cdot 100 = 1000", 40).move_to(V(X, 0.1))
        f3 = formel(r"1\ \text{dm}^3 = 1000\ \text{cm}^3", 48).move_to(V(X, -0.8))
        self.schritt("10 Schichten zu 100 Würfeln: 10 · 10 · 10 = 1000. Also ist 1 dm³ = 1000 cm³.")
        self.play(Write(f2))
        self.play(Write(f3))
        self.pause(3)

        # 5 — drei Richtungen
        self.schritt("Ein Körper hat drei Richtungen – darum ×1000. Das Komma rückt um drei Stellen.")
        self.play(Indicate(l1, color=ROT, scale_factor=1.3))
        self.play(Indicate(l2, color=ROT, scale_factor=1.3))
        self.play(Indicate(l3, color=ROT, scale_factor=1.3))
        self.pause(2)

        # 6 — Liter
        f4 = formel(r"1\ \text{dm}^3 = 1\ \text{l} \qquad 1\ \text{cm}^3 = 1\ \text{ml}", 40).move_to(V(X, -2.0))
        wasser = VGroup(*schichten)
        self.schritt("Und: In diesen Würfel passt genau 1 Liter. 1 dm³ = 1 l, 1 cm³ = 1 ml.")
        self.play(FadeOut(zaehler), wasser.animate.set_fill(BLAU, 0.85), run_time=2)
        self.play(Write(f4))
        self.merksatz(f4)
        self.pause(3.5)
