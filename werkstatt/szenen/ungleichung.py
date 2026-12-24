from matheo_stil import *

META = {
    "id": "ungleichung-zeichen-drehen",
    "titel": "Ungleichungen lösen – wann dreht sich das Zeichen?",
    "lernziele": ["M3K7-7a-5", "M3K7-7a-6"],
    "uebungen": ["m3-7a-ungl", "m3-7a-ganzzahl"],
    "kernidee": "Ungleichungen löst man wie Gleichungen. Nur wenn man mit einer negativen Zahl malnimmt oder teilt, "
                "dreht sich das Zeichen – weil sich auf der Zahlengeraden die Reihenfolge umkehrt.",
    "merksatz": "Mal oder durch eine negative Zahl: < wird zu >, und > wird zu <.",
}

E = 0.75
Y = -1.5
x = lambda n: n * E


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ungleichungen lösen")
        XL = -3.4

        # 1
        g1 = formel(r"3x + 2 < 14", 48).move_to(V(XL, 2.1))
        self.schritt("Eine Ungleichung löst man fast wie eine Gleichung. Beispiel: 3x + 2 < 14.")
        self.play(Write(g1))
        self.pause(2.0)

        # 2 – umformen
        g2 = formel(r"3x < 12", 48).move_to(V(XL, 1.2))
        g3 = formel(r"x < 4", 48, color=BLAU).move_to(V(XL, 0.3))
        o1 = formel(r"|\ -2", 34, color=ROT).move_to(V(XL + 2.4, 2.1))
        o2 = formel(r"|\ :3", 34, color=ROT).move_to(V(XL + 2.4, 1.2))
        self.schritt("Auf beiden Seiten minus 2: 3x < 12. Dann durch 3: x < 4.")
        self.play(Write(o1)); self.play(Write(g2))
        self.play(Write(o2)); self.play(Write(g3))
        self.pause(2.0)

        # 3 – Zahlengerade
        linie = Arrow(V(-6.5, Y), V(6.6, Y), buff=0, stroke_width=3, tip_length=0.22, color=TINTE)
        zahlen = VGroup(*[VGroup(Line(V(x(n), Y - 0.1), V(x(n), Y + 0.1), stroke_width=2),
                                 formel(str(n), 26).move_to(V(x(n), Y - 0.4))) for n in range(-8, 9)])
        loes = Line(V(-6.5, Y), V(x(4), Y), color=BLAU, stroke_width=10)
        kreis = Circle(radius=0.12, color=BLAU, stroke_width=4, fill_color=PAPIER, fill_opacity=1).move_to(V(x(4), Y))
        self.schritt("Lösung: alle Zahlen kleiner als 4. Die 4 selbst gehört nicht dazu (leerer Kreis).")
        self.play(GrowArrow(linie), FadeIn(zahlen))
        self.play(Create(loes), run_time=1.2)
        self.play(FadeIn(kreis))
        self.pause(2.5)

        # 4 – Achtung
        self.schritt("Achtung! Rechnest du mal oder durch eine negative Zahl, dreht sich das Zeichen.")
        self.play(FadeOut(loes), FadeOut(kreis))
        self.pause(2.0)

        # 5 – warum
        XR = 3.4
        w1 = formel(r"2 < 5", 46).move_to(V(XR, 2.1))
        w2 = formel(r"-2 > -5", 46, color=ROT).move_to(V(XR, 1.2))
        ow = formel(r"\cdot(-1)", 34, color=ROT).move_to(V(XR + 1.9, 1.65))
        p2, p5 = Dot(V(x(2), Y), radius=0.11, color=BLAU), Dot(V(x(5), Y), radius=0.11, color=BLAU)
        self.schritt("Warum? 2 < 5. Mal (−1) gibt −2 und −5. Und −2 liegt rechts von −5: −2 > −5.")
        self.play(Write(w1), FadeIn(p2), FadeIn(p5))
        self.play(Write(ow))
        self.play(p2.animate.move_to(V(x(-2), Y)).set_color(ROT), p5.animate.move_to(V(x(-5), Y)).set_color(ROT), run_time=1.5)
        self.play(Write(w2))
        self.pause(2.5)

        # 6 – Beispiel
        b1 = formel(r"-2x < 6", 46).move_to(V(XR, 0.3))
        ob = formel(r"|\ :(-2)", 34, color=ROT).move_to(V(XR + 2.0, 0.3))
        b2 = formel(r"x > -3", 46, color=ROT).move_to(V(XR, -0.55))
        self.schritt("Beispiel: −2x < 6. Durch (−2) teilen: x > −3. Das Zeichen hat sich gedreht!")
        self.play(FadeOut(p2), FadeOut(p5))
        self.play(Write(b1), Write(ob))
        self.play(Write(b2))
        loes2 = Line(V(x(-3), Y), V(6.6, Y), color=ROT, stroke_width=10)
        k2 = Circle(radius=0.12, color=ROT, stroke_width=4, fill_color=PAPIER, fill_opacity=1).move_to(V(x(-3), Y))
        self.play(Create(loes2), FadeIn(k2))
        self.merksatz(VGroup(w1, w2))
        self.pause(3.5)
