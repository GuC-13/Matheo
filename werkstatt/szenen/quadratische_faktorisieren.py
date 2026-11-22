from matheo_stil import *

META = {
    "id": "quadratische-gleichung-faktorisieren",
    "titel": "Quadratische Gleichung – faktorisieren und Nullprodukt",
    "lernziele": ["M3K7-7a-3"],
    "uebungen": ["m3-7a-quad", "m3-3b-2"],
    "kernidee": "x² − 5x + 6 = 0 lässt sich als (x − 2)(x − 3) = 0 schreiben. Ein Produkt ist nur dann 0, wenn ein Faktor 0 ist. "
                "Darum gibt es zwei Lösungen: x = 2 oder x = 3.",
    "merksatz": "Produkt = 0 → ein Faktor = 0. Zwei Lösungen möglich.",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Eine Gleichung mit x²")
        g = formel(r"x^2 - 5x + 6 = 0", 60).move_to(V(-2.8, 2.0))

        # 1
        self.schritt("Diese Gleichung hat ein x². Wir lösen sie, indem wir sie als Produkt schreiben.")
        self.play(Write(g))
        self.pause(2.5)

        # 2
        such = VGroup(formel(r"\text{mal: } 6", 44), formel(r"\text{plus: } 5", 44)).arrange(DOWN, buff=0.3).move_to(V(3.6, 1.6))
        paar = formel(r"2 \cdot 3 = 6, \quad 2 + 3 = 5", 44, color=BLAU).move_to(V(3.2, 0.3))
        self.schritt("Schritt 1: Zwei Zahlen suchen: mal gerechnet 6, zusammengezählt 5. Das sind 2 und 3.")
        self.play(FadeIn(such))
        self.play(Write(paar))
        self.pause(2.5)

        # 3
        f = MathTex("(x - 2)", r"\cdot", "(x - 3)", "= 0", font_size=60).move_to(V(-2.8, 0.6))
        f[0].set_color(VIOLETT)
        f[2].set_color(GRUEN)
        self.schritt("Schritt 2: Die Gleichung als Produkt schreiben: (x − 2) · (x − 3) = 0.")
        self.play(Write(f))
        self.pause(2.5)

        # 4
        n = Text("Ein Produkt ist nur 0, wenn ein Faktor 0 ist.", font_size=30, color=ROT).move_to(V(0, -0.6))
        self.schritt("Ein Produkt ist nur 0, wenn einer der Faktoren 0 ist. Zum Beispiel 0 · 7 = 0.")
        self.play(FadeIn(n))
        self.pause(2.5)

        # 5
        l1 = formel(r"x - 2 = 0 \Rightarrow x = 2", 46, color=VIOLETT).move_to(V(-3.3, -1.7))
        l2 = formel(r"x - 3 = 0 \Rightarrow x = 3", 46, color=GRUEN).move_to(V(2.7, -1.7))
        oder = Text("oder", font_size=30).move_to(V(-0.3, -1.7))
        self.schritt("Schritt 3: Also ist x − 2 = 0 oder x − 3 = 0. Die Lösungen: x = 2 oder x = 3.")
        self.play(TransformFromCopy(f[0], l1))
        self.play(FadeIn(oder), TransformFromCopy(f[2], l2))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Als Produkt schreiben. Jeder Faktor kann 0 sein – das gibt die Lösungen.")
        self.merksatz(VGroup(l1, oder, l2), ROT)
        self.pause(3.5)
