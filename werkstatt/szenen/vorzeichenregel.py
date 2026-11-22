from matheo_stil import *

META = {
    "id": "vorzeichenregel",
    "titel": "Minus mal Minus gibt Plus – die Vorzeichenregel",
    "lernziele": ["M1K6-6c-1"],
    "uebungen": ["6c-mul", "6c-div"],
    "kernidee": "Bei Mal und Geteilt rechnet man zuerst ohne Vorzeichen. Dann: gleiche Vorzeichen ergeben plus, "
                "verschiedene Vorzeichen ergeben minus. Die Reihe (−3)·2, (−3)·1, (−3)·0 … zeigt, warum.",
    "merksatz": "Gleiche Vorzeichen → plus. Verschiedene Vorzeichen → minus.",
}

REIHE = [(2, "-6"), (1, "-3"), (0, "0"), (-1, "3"), (-2, "6")]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Mal rechnen mit negativen Zahlen")
        X = 3.4

        # 1
        self.schritt("Was gibt (−3) · 4? Das heisst: 4-mal −3. Wir gehen 4 Sprünge nach links.")
        nl = NumberLine(x_range=[-13, 1, 1], length=12.5, color=TINTE, include_numbers=False).move_to(V(0, 1.6))
        nums = VGroup(*[formel(str(n), 22).next_to(nl.n2p(n), DOWN, 0.15) for n in (-12, -9, -6, -3, 0)])
        self.play(Create(nl), FadeIn(nums))
        bs = VGroup(*[sprung(nl.n2p(-3 * i), nl.n2p(-3 * (i + 1)), True, ROT) for i in range(4)])
        self.play(LaggedStart(*[Create(b) for b in bs], lag_ratio=0.5), run_time=2.0)
        f = formel(r"(-3)\cdot 4 = -12", 44).move_to(V(0, 0.4))
        self.play(Write(f))
        self.pause(2.0)

        # 2
        self.play(FadeOut(VGroup(nl, nums, bs)), f.animate.move_to(V(-3.6, 2.2)))
        self.schritt("Schritt 1: Und (−3) · (−2)? Schau die Reihe an: Das Ergebnis wird jedes Mal um 3 grösser.")
        zeilen = VGroup()
        for i, (b, e) in enumerate(REIHE):
            z = formel(r"(-3)\cdot %s = %s" % (f"({b})" if b < 0 else str(b), e), 40).move_to(V(-3.6, 1.2 - 0.75 * i))
            zeilen.add(z)
        for z in zeilen[:3]:
            self.play(Write(z), run_time=0.8)
        pfeile = VGroup(*[Text("+3", font_size=24, color=GRUEN).move_to(V(-0.7, 0.85 - 0.75 * i)) for i in range(4)])
        self.play(FadeIn(pfeile[:2]))
        self.pause(1.0)
        self.play(Write(zeilen[3]), FadeIn(pfeile[2]))
        self.play(Write(zeilen[4]), FadeIn(pfeile[3]))
        self.play(zeilen[3:].animate.set_color(GRUEN))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Also: Minus mal Minus ergibt Plus. Minus mal Plus ergibt Minus.")
        regel = VGroup(
            formel(r"+ \cdot + = +", 42), formel(r"- \cdot - = +", 42, color=GRUEN),
            formel(r"+ \cdot - = -", 42), formel(r"- \cdot + = -", 42, color=ROT)).arrange(DOWN, buff=0.3).move_to(V(X, 1.0))
        self.play(LaggedStart(*[Write(r) for r in regel], lag_ratio=0.3))
        self.pause(2.5)

        # 4
        self.schritt("Schritt 3: Beim Teilen gilt dieselbe Regel: (−12) : (−4) = 3.")
        d = formel(r"(-12) : (-4) = 3", 42, color=BLAU).move_to(V(X, -1.0))
        self.play(Write(d))
        self.pause(2.5)

        # 5
        m = Text("Gleiche Vorzeichen → plus\nverschiedene → minus", font_size=28).move_to(V(X, -2.2))
        self.schritt("Merke: Gleiche Vorzeichen ergeben plus, verschiedene Vorzeichen ergeben minus.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
