from matheo_stil import *

META = {
    "id": "potenz-negative-basis",
    "titel": "Potenzen mit negativer Basis – gerader oder ungerader Exponent?",
    "lernziele": ["M1K6-6c-2"],
    "uebungen": ["6c-potenz"],
    "kernidee": "(−2)⁴ heisst (−2)·(−2)·(−2)·(−2). Je zwei Minus geben ein Plus. Bei geradem Exponenten ist das "
                "Ergebnis positiv, bei ungeradem negativ. Achtung: −2² ohne Klammer ist −4.",
    "merksatz": "Gerader Exponent → plus. Ungerader Exponent → minus. Klammer beachten!",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Potenzen mit negativer Basis")
        X = 3.6

        # 1
        self.schritt("Der Exponent 4 sagt: Die Basis kommt 4-mal als Faktor vor.")
        f = formel(r"(-2)^4 = (-2)\cdot(-2)\cdot(-2)\cdot(-2)", 44).move_to(V(-0.5, 2.1))
        self.play(Write(f))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Immer zwei Minus zusammen ergeben ein Plus.")
        b1 = Brace(f[0][6:15], DOWN, color=GRUEN)
        b2 = Brace(f[0][16:25], DOWN, color=GRUEN)
        t1 = formel("+4", 36, color=GRUEN).next_to(b1, DOWN, 0.1)
        t2 = formel("+4", 36, color=GRUEN).next_to(b2, DOWN, 0.1)
        self.play(GrowFromCenter(b1), GrowFromCenter(b2), Write(t1), Write(t2))
        r = formel(r"= 16", 44, color=GRUEN).next_to(f, RIGHT, 0.25)
        self.play(Write(r))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Wir rechnen eine Reihe. Das Vorzeichen wechselt jedes Mal.")
        self.play(FadeOut(VGroup(b1, b2, t1, t2)))
        reihe = VGroup(formel(r"(-2)^1 = -2", 40, color=ROT), formel(r"(-2)^2 = +4", 40, color=GRUEN),
                       formel(r"(-2)^3 = -8", 40, color=ROT), formel(r"(-2)^4 = +16", 40, color=GRUEN)
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(V(-3.6, -0.3))
        self.play(LaggedStart(*[Write(z) for z in reihe], lag_ratio=0.5), run_time=3.0)
        tg = Text("gerader Exponent → plus", font_size=28, color=GRUEN).move_to(V(X, 0.7))
        tu = Text("ungerader Exponent → minus", font_size=28, color=ROT).move_to(V(X, 0.1))
        self.play(FadeIn(tg), FadeIn(tu))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 3: Achtung Klammer! Bei −2² gehört das Minus nicht zur Basis: −2² = −4.")
        k = formel(r"-2^2 = -(2\cdot 2) = -4", 40, color=VIOLETT).move_to(V(X, -0.75))
        self.play(Write(k))
        self.pause(2.5)

        # 5
        m = Text("Gerader Exponent → plus\nUngerader → minus", font_size=28).move_to(V(X, -2.05))
        self.schritt("Merke: Gerader Exponent ergibt plus, ungerader ergibt minus. Klammer beachten!")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
