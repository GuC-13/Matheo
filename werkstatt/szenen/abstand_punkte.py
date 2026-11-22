from matheo_stil import *

META = {
    "id": "pythagoras-abstand-koordinaten",
    "titel": "Abstand zweier Punkte im Koordinatensystem",
    "lernziele": ["M2K2-2a-6"],
    "uebungen": ["m2-2a-distanz"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Der waagrechte und der senkrechte Unterschied zweier Punkte sind die Katheten eines "
                "rechtwinkligen Dreiecks. Die Verbindungsstrecke ist die Hypotenuse.",
    "merksatz": "Abstand = √(Unterschied der x-Werte² + Unterschied der y-Werte²).",
}

E = 0.78                         # Länge einer Einheit
O = V(-6.3, -2.45)               # Ursprung


def K(x, y):
    return O + V(x * E, y * E)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Abstand zweier Punkte")
        X = 3.7

        gitter = VGroup(*[Line(K(i, 0), K(i, 6), color=GRAU, stroke_width=1, stroke_opacity=0.5) for i in range(1, 8)],
                        *[Line(K(0, j), K(7, j), color=GRAU, stroke_width=1, stroke_opacity=0.5) for j in range(1, 7)])
        ax = Arrow(K(0, 0), K(7.5, 0), buff=0, stroke_width=3, color=TINTE, max_tip_length_to_length_ratio=0.03)
        ay = Arrow(K(0, 0), K(0, 6.5), buff=0, stroke_width=3, color=TINTE, max_tip_length_to_length_ratio=0.035)
        zahlen = VGroup(*[formel(str(i), 24).move_to(K(i, -0.35)) for i in range(1, 8)],
                        *[formel(str(j), 24).move_to(K(-0.35, j)) for j in range(1, 7)],
                        formel("x", 30).move_to(K(7.8, 0)), formel("y", 30).move_to(K(0, 6.8)))
        P, Q, Ecke = K(1, 2), K(5, 5), K(5, 2)

        # 1 — zwei Punkte
        pp, pq = punkt(P, ROT, 0.1), punkt(Q, ROT, 0.1)
        lp = formel("P(1|2)", 32).move_to(K(1.25, 1.45))
        lq = formel("Q(5|5)", 32).next_to(Q, UP, buff=0.15)
        pq_linie = DashedLine(P, Q, color=ROT, stroke_width=5)
        frage = formel("?", 44, color=ROT).move_to((P + Q) / 2 + V(-0.3, 0.3))
        self.schritt("Zwei Punkte: P(1|2) und Q(5|5). Wie lang ist die Strecke PQ?")
        self.play(FadeIn(gitter), Create(ax), Create(ay), FadeIn(zahlen))
        self.play(FadeIn(pp, lp), FadeIn(pq, lq))
        self.play(Create(pq_linie), FadeIn(frage))
        self.pause(2.5)

        # 2 — waagrecht
        wl = Line(P, Ecke, color=BLAU, stroke_width=7)
        wt = formel("4", 40, color=BLAU).next_to(wl, DOWN, buff=0.12)
        f1 = formel("5 - 1 = 4", 40, color=BLAU).move_to([X, 1.9, 0])
        self.schritt("Waagrecht von P aus: von x = 1 bis x = 5 sind es 4 Einheiten.")
        self.play(Create(wl), Write(wt), Write(f1))
        self.pause(2.5)

        # 3 — senkrecht
        sl = Line(Ecke, Q, color=GRUEN, stroke_width=7)
        st = formel("3", 40, color=GRUEN).next_to(sl, RIGHT, buff=0.12)
        f2 = formel("5 - 2 = 3", 40, color=GRUEN).move_to([X, 1.2, 0])
        self.schritt("Senkrecht hinauf zu Q: von y = 2 bis y = 5 sind es 3 Einheiten.")
        self.play(Create(sl), Write(st), Write(f2))
        self.play(Create(rechter_winkel(Ecke, P, Q, 0.25)))
        self.pause(2.5)

        # 4 — Dreieck
        d = flaeche([P, Ecke, Q], GELB, 0.45, randbreite=0)
        strecke = Line(P, Q, color=ROT, stroke_width=7)
        dt = formel("d", 40, color=ROT).move_to(frage)
        f3 = formel("d^2 = 4^2 + 3^2 = 25", 40).move_to([X, 0.2, 0])
        f4 = formel(r"d = \sqrt{25} = 5", 44).move_to([X, -0.6, 0])
        self.schritt("Ein rechtwinkliges Dreieck! Die Strecke PQ ist die Hypotenuse.")
        self.play(FadeIn(d), ReplacementTransform(pq_linie, strecke), ReplacementTransform(frage, dt))
        self.add(wl, sl, pp, pq)
        self.play(Write(f3))
        self.play(Write(f4))
        self.pause(3)

        # 5 — allgemein
        f5 = formel(r"d = \sqrt{(x_Q - x_P)^2 + (y_Q - y_P)^2}", 34).move_to([X - 0.2, -1.9, 0])
        self.schritt("Allgemein: Die Unterschiede der x-Werte und der y-Werte sind die Katheten.")
        self.play(Write(f5))
        self.merksatz(f5)
        self.pause(3.5)
