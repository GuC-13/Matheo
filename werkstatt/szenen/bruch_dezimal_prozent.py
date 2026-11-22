from matheo_stil import *

META = {
    "id": "bruch-dezimal-prozent",
    "titel": "Bruch, Dezimalzahl, Prozent – drei Namen für denselben Teil",
    "lernziele": ["M3K6-6a-1", "M2K1-1a-5"],
    "uebungen": ["m3-6a-fdp", "m2-1a-fdp", "bw-b2d", "bw-d2p"],
    "kernidee": "3/4, 0.75 und 75 % beschreiben denselben Teil. Bruch → Dezimalzahl: Zähler durch Nenner. "
                "Dezimalzahl → Prozent: mal 100. Hundertstel sind die Brücke.",
    "merksatz": "Bruch → Dezimalzahl: Zähler : Nenner. Dezimalzahl → Prozent: · 100.",
}

Z = 0.4
X0, Y0 = -6.1, 1.9


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Drei Namen für denselben Teil")
        X = 2.9
        felder = VGroup(*[Square(Z, color=TINTE, stroke_width=1.5, fill_color=PAPIER, fill_opacity=1)
                          .move_to(V(X0 + Z / 2 + Z * c, Y0 - Z / 2 - Z * r)) for r in range(10) for c in range(10)])

        # 1
        self.schritt("Drei Viertel des Feldes sind gefärbt. Wie kann man das aufschreiben?")
        self.play(FadeIn(felder))
        viertel = VGroup(*[felder[r * 10 + c] for r in range(10) for c in range(10) if not (r >= 5 and c >= 5)])
        self.play(viertel.animate.set_fill(BLAU, 0.6), run_time=1.2)
        linien = VGroup(Line(V(X0, Y0 - 5 * Z), V(X0 + 10 * Z, Y0 - 5 * Z), stroke_width=5),
                        Line(V(X0 + 5 * Z, Y0), V(X0 + 5 * Z, Y0 - 10 * Z), stroke_width=5))
        self.play(Create(linien))
        bruch = formel(r"\frac{3}{4}", 64, color=BLAU).move_to(V(X - 2.2, 1.6))
        self.play(Write(bruch))
        self.pause(2.5)

        # 2 – Dezimalzahl
        pf1 = Arrow(V(X - 1.6, 1.6), V(X - 0.4, 1.6), buff=0, color=TINTE, stroke_width=4, tip_length=0.2)
        dez = formel("0.75", 56, color=GRUEN).move_to(V(X + 0.6, 1.6))
        r1 = formel("3 : 4 = 0.75", 34).move_to(V(X, 0.6))
        self.schritt("Bruch zu Dezimalzahl: Zähler durch Nenner rechnen. 3 : 4 = 0.75.")
        self.play(GrowArrow(pf1))
        self.play(Write(r1))
        self.play(TransformFromCopy(r1[0][-4:], dez))
        self.pause(2.5)

        # 3 – Prozent
        pf2 = Arrow(V(X + 1.5, 1.6), V(X + 2.5, 1.6), buff=0, color=TINTE, stroke_width=4, tip_length=0.2)
        proz = formel(r"75\,\%", 56, color=ROT).move_to(V(X + 3.4, 1.6))
        r2 = formel(r"0.75 \cdot 100 = 75", 34).move_to(V(X + 1.6, -0.2))
        self.schritt("Dezimalzahl zu Prozent: mal 100 rechnen. 0.75 · 100 = 75. Also 75 %.")
        self.play(GrowArrow(pf2))
        self.play(Write(r2))
        self.play(FadeIn(proz, scale=1.3))
        self.pause(2.5)

        # 4 – im Feld zählen
        self.schritt("Zähl im Feld nach: 75 von 100 Feldern sind gefärbt. Prozent heisst «von 100».")
        self.play(FadeOut(linien))
        self.play(LaggedStart(*[Indicate(viertel[i], scale_factor=1.15, color=ROT) for i in range(0, 75, 5)], lag_ratio=0.1), run_time=1.6)
        self.pause(2.0)

        # 5 – Hundertstel als Brücke
        r3 = formel(r"\frac{3}{4} = \frac{75}{100} = 0.75 = 75\,\%", 42).move_to(V(X + 0.6, -1.4))
        self.schritt("Trick: Auf Hundertstel erweitern. 3/4 = 75/100. Das sind 0.75 oder 75 %.")
        self.play(Write(r3))
        self.pause(2.5)

        # 6
        self.schritt("Drei Namen, ein Teil: Bruch, Dezimalzahl und Prozent sind gleich viel.")
        self.merksatz(r3)
        self.pause(3.5)
