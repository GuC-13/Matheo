from matheo_stil import *

META = {
    "id": "spiegelachse-finden",
    "titel": "Die Spiegelachse finden – mit der Mittelsenkrechten",
    "lernziele": ["M1K1-1c-6"],
    "uebungen": ["1c-bildpunkt", "1c-konstruktion"],
    "kernidee": "Original- und Bildpunkt liegen gleich weit von der Achse entfernt, ihre Verbindung steht senkrecht "
                "auf der Achse. Darum ist die Spiegelachse die Mittelsenkrechte von A und A'.",
    "merksatz": "Spiegelachse = Mittelsenkrechte von A und A'.",
}

O = V(-2.4, 0.0)
N = V(np.cos(70 * DEGREES), np.sin(70 * DEGREES))   # Richtung der Achse


def spiegel(p):
    d = p - O
    return O + 2 * (d @ N) * N - d


P = {"A": V(-5.6, -0.6), "B": V(-4.0, -1.8), "C": V(-4.6, 0.9)}
BILD = {k: spiegel(p) for k, p in P.items()}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wo ist die Spiegelachse?")
        X = 3.9
        d1 = Polygon(*P.values(), color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.45)
        d2 = Polygon(*BILD.values(), color=TINTE, stroke_width=4, fill_color=GRUEN, fill_opacity=0.45)
        off = {"A": V(-0.35, 0), "B": V(0, -0.35), "C": V(-0.1, 0.35)}
        off2 = {"A": V(0.4, 0), "B": V(0.3, -0.3), "C": V(0.25, 0.3)}
        l1 = VGroup(*[formel(k, 32).move_to(p + off[k]) for k, p in P.items()])
        l2 = VGroup(*[formel(k + "'", 32).move_to(BILD[k] + off2[k]) for k in P])

        # 1
        self.schritt("Das grüne Dreieck ist das Spiegelbild vom blauen. Aber wo liegt die Spiegelachse?")
        self.play(FadeIn(d1), FadeIn(d2), Write(l1), Write(l2))
        self.pause(2.5)

        # 2
        A, A2 = P["A"], BILD["A"]
        self.schritt("Schritt 1: Einen Punkt mit seinem Bildpunkt verbinden: A mit A'.")
        aa = DashedLine(A, A2, color=GRAU, stroke_width=3)
        self.play(Create(aa))
        self.pause(1.5)

        # 3
        M = (A + A2) / 2
        self.schritt("Schritt 2: Die Mittelsenkrechte von A und A' konstruieren. Das ist die Spiegelachse!")
        r = 0.62 * np.linalg.norm(A2 - A)
        dir_aa = A2 - A
        ang = np.arctan2(dir_aa[1], dir_aa[0])
        b1 = Arc(radius=r, start_angle=ang - 0.45, angle=0.9, arc_center=A, color=GRAU, stroke_width=3)
        b2 = Arc(radius=r, start_angle=ang + PI - 0.45, angle=0.9, arc_center=A2, color=GRAU, stroke_width=3)
        self.play(Create(b1), Create(b2))
        s = Line(O - 3.0 * N, O + 3.0 * N, color=ROT, stroke_width=5)
        self.play(Create(s), run_time=1.5)
        self.play(Create(rechter_winkel(M, M + N, A2, 0.22)))
        self.pause(2.0)

        # 4
        B, B2 = P["B"], BILD["B"]
        self.schritt("Schritt 3: Kontrolle mit B und B'. Auch ihre Verbindung wird von der Achse senkrecht halbiert.")
        bb = DashedLine(B, B2, color=GRAU, stroke_width=3)
        self.play(Create(bb))
        Mb = (B + B2) / 2
        self.play(Create(rechter_winkel(Mb, Mb + N, B2, 0.22, GRUEN, 4)))
        self.pause(2.5)

        # 5
        m = Text("Spiegelachse =\nMittelsenkrechte\nvon A und A'", font_size=30).move_to(V(X, 0.2))
        self.schritt("Merke: Die Spiegelachse ist die Mittelsenkrechte von einem Punkt und seinem Bildpunkt.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
