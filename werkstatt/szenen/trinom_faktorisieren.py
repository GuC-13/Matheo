from matheo_stil import *

META = {
    "id": "trinom-faktorisieren",
    "titel": "Trinome faktorisieren – zwei Zahlen suchen",
    "lernziele": ["M3K3-3b-3"],
    "uebungen": ["m3-3b-3", "m3-3b-4", "m3-3b-2"],
    "kernidee": "Bei x² + bx + c sucht man zwei Zahlen, deren Produkt c und deren Summe b ist. Dann gilt "
                "x² + bx + c = (x + p)(x + q). Beispiel: x² + 7x + 12 = (x + 3)(x + 4), weil 3 · 4 = 12 und 3 + 4 = 7.",
    "merksatz": "x² + bx + c: Zwei Zahlen mit Produkt c und Summe b.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Trinome faktorisieren")
        X = 3.4

        # 1
        self.schritt("Wir wollen x² + 7x + 12 als Produkt von zwei Klammern schreiben.")
        t = MathTex(r"x^2", r"+", r"7", r"x", r"+", r"12", font_size=60).move_to(V(-2.6, 2.0))
        self.play(Write(t))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Gesucht sind zwei Zahlen: mal gibt 12, plus gibt 7.")
        self.play(t[5].animate.set_color(ROT), t[2].animate.set_color(BLAU))
        r1 = formel(r"\square \cdot \square = 12", 40, color=ROT).move_to(V(X, 2.0))
        r2 = formel(r"\square + \square = 7", 40, color=BLAU).move_to(V(X, 1.2))
        self.play(Write(r1), Write(r2))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Teilerpaare von 12 probieren: 1 und 12, 2 und 6, 3 und 4. 3 + 4 = 7!")
        paare = VGroup(*[formel(p, 38) for p in [r"1 \cdot 12 \;\to\; 13", r"2 \cdot 6 \;\to\; 8", r"3 \cdot 4 \;\to\; 7"]]
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(V(-2.8, 0.3))
        for p in paare:
            self.play(FadeIn(p), run_time=0.6)
        self.play(paare[2].animate.set_color(GRUEN), Circumscribe(paare[2], color=GRUEN))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Die Zahlen kommen in die Klammern: (x + 3)(x + 4).")
        f = formel(r"x^2 + 7x + 12 = (x+3)(x+4)", 50, color=GRUEN).move_to(V(-0.4, -1.7))
        self.play(Write(f))
        self.pause(2.0)

        # 5
        m = Text("Produkt = c\nSumme = b", font_size=30).move_to(V(X, -0.1))
        self.schritt("Merke: Zwei Zahlen suchen – ihr Produkt ist c, ihre Summe ist b.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
