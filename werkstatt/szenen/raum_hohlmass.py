from matheo_stil import *

META = {
    "id": "raummass-hohlmass",
    "titel": "Raummass und Hohlmass – 1 dm³ = 1 Liter",
    "lernziele": ["M1K9-9b-1"],
    "uebungen": ["9b-hohlmass", "3c-vol-units"],
    "kernidee": "Ein Würfel mit 1 dm Kante fasst genau 1 Liter. Darum gilt 1 dm³ = 1 l und 1 cm³ = 1 ml. "
                "1 m³ sind 1000 Liter.",
    "merksatz": "1 dm³ = 1 l · 1 cm³ = 1 ml · 1 m³ = 1000 l",
}

K = 1.5


def P(x, y, z, o):
    return o + V(K * (x + 0.5 * y), K * (z + 0.4 * y))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Raummass und Hohlmass")
        X = 2.8
        o = V(-5.6, -1.6)
        vorne = Polygon(P(0, 0, 0, o), P(1, 0, 0, o), P(1, 0, 1, o), P(0, 0, 1, o), color=TINTE, stroke_width=4,
                        fill_color=BLAU, fill_opacity=0.25)
        oben = Polygon(P(0, 0, 1, o), P(1, 0, 1, o), P(1, 1, 1, o), P(0, 1, 1, o), color=TINTE, stroke_width=4,
                       fill_color=BLAU, fill_opacity=0.15)
        rechts = Polygon(P(1, 0, 0, o), P(1, 1, 0, o), P(1, 1, 1, o), P(1, 0, 1, o), color=TINTE, stroke_width=4,
                         fill_color=BLAU, fill_opacity=0.35)
        lab = Text("1 dm = 10 cm", font_size=24).next_to(vorne, DOWN, 0.15)

        # 1
        self.schritt("Ein Würfel hat 1 dm Kantenlänge, also 10 cm. Sein Volumen ist 1 dm³.")
        self.play(FadeIn(vorne), FadeIn(oben), FadeIn(rechts), FadeIn(lab))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Wir füllen ihn mit Wasser. Es passt genau 1 Liter hinein.")
        wasser = Polygon(P(0, 0, 0, o), P(1, 0, 0, o), P(1, 0, 0.02, o), P(0, 0, 0.02, o), stroke_width=0,
                         fill_color=BLAU, fill_opacity=0.7)
        voll = Polygon(P(0, 0, 0, o), P(1, 0, 0, o), P(1, 0, 1, o), P(0, 0, 1, o), stroke_width=0,
                       fill_color=BLAU, fill_opacity=0.7)
        self.add(wasser)
        self.play(Transform(wasser, voll), run_time=2.5)
        f1 = formel(r"1\text{ dm}^3 = 1\text{ l}", 52, color=BLAU).move_to(V(X, 2.0))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Ein kleiner Würfel mit 1 cm Kante fasst 1 Milliliter.")
        f2 = formel(r"1\text{ cm}^3 = 1\text{ ml}", 46, color=GRUEN).move_to(V(X, 1.0))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: In einen Würfel mit 1 m Kante passen 10 · 10 · 10 = 1000 Liter.")
        f3 = formel(r"1\text{ m}^3 = 1000\text{ l}", 46, color=VIOLETT).move_to(V(X, 0.0))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        self.schritt("Beispiel: Ein Aquarium mit 60 dm³ fasst 60 Liter.")
        b = formel(r"60\text{ dm}^3 = 60\text{ l}", 42).move_to(V(X, -1.0))
        self.play(Write(b))
        self.pause(2.0)

        # 6
        m = Text("1 dm³ = 1 l   ·   1 cm³ = 1 ml", font_size=30).move_to(V(X, -2.1))
        self.schritt("Merke: 1 dm³ ist 1 Liter, 1 cm³ ist 1 Milliliter.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
