from matheo_stil import *

META = {
    "id": "primfaktoren-baum",
    "titel": "Primfaktorzerlegung mit dem Faktorbaum",
    "lernziele": ["M1K2-2c-2"],
    "uebungen": ["2c-primfaktor", "2c-prim", "2c-pfz-zahl"],
    "kernidee": "Primzahlen haben genau zwei Teiler (1 und sich selbst). Jede Zahl kann man so lange in Faktoren zerlegen, "
                "bis nur noch Primzahlen übrig sind.",
    "merksatz": "Zerlegen, bis nur noch Primzahlen dastehen: 60 = 2 · 2 · 3 · 5",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zahlen in Primzahlen zerlegen")
        X = 3.6
        prim = VGroup(Text("Primzahlen:", font_size=28, color=GRUEN), formel(r"2,\ 3,\ 5,\ 7,\ 11,\ 13,\ \ldots", 40, color=GRUEN)).arrange(DOWN, buff=0.2).move_to(V(X, 1.9))
        P = {"60": V(-3.0, 2.0), "6": V(-4.5, 0.6), "10": V(-1.5, 0.6), "2a": V(-5.3, -0.8), "3": V(-3.7, -0.8), "2b": V(-2.3, -0.8), "5": V(-0.7, -0.8)}
        txt = {"2a": "2", "2b": "2"}

        def knoten(k, farbe=TINTE):
            return formel(txt.get(k, k), 54, color=farbe).move_to(P[k])

        def ast(a, b):
            return Line(P[a] + (P[b] - P[a]) * 0.22, P[b] - (P[b] - P[a]) * 0.25, stroke_width=3, color=GRAU)

        # 1
        self.schritt("Eine Primzahl kann man nur durch 1 und durch sich selbst teilen.")
        self.play(FadeIn(prim))
        self.pause(2.5)

        # 2
        n60 = knoten("60")
        self.schritt("Wir zerlegen 60. Schritt 1: Zwei Zahlen suchen, die mal gerechnet 60 geben: 6 · 10.")
        self.play(Write(n60))
        self.play(Create(ast("60", "6")), Create(ast("60", "10")))
        self.play(Write(knoten("6")), Write(knoten("10")))
        self.pause(2.5)

        # 3
        self.schritt("Schritt 2: 6 und 10 sind keine Primzahlen. Weiter zerlegen: 6 = 2 · 3, 10 = 2 · 5.")
        for a, b in (("6", "2a"), ("6", "3"), ("10", "2b"), ("10", "5")):
            self.play(Create(ast(a, b)), Write(knoten(b, GRUEN)), run_time=0.6)
        self.pause(2.5)

        # 4
        kreise = VGroup(*[Circle(0.38, color=GRUEN, stroke_width=4).move_to(P[k]) for k in ("2a", "3", "2b", "5")])
        self.schritt("Unten stehen nur noch Primzahlen. Wir kreisen sie ein – fertig zerlegt.")
        self.play(Create(kreise))
        self.pause(2.0)

        # 5
        e = formel(r"60 = 2 \cdot 2 \cdot 3 \cdot 5", 54, color=GOLD).move_to(V(X - 0.3, -0.2))
        self.schritt("Schritt 3: Alle Primzahlen der Grösse nach aufschreiben: 60 = 2 · 2 · 3 · 5.")
        self.play(Write(e))
        pr = formel(r"\text{Probe: } 4 \cdot 15 = 60\ \checkmark", 38).move_to(V(X - 0.3, -1.3))
        self.play(Write(pr))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Zerlegen, bis nur noch Primzahlen übrig sind. Das Ergebnis ist immer gleich.")
        self.merksatz(e)
        self.pause(3.5)
