from matheo_stil import *

META = {
    "id": "potenz-grundidee",
    "titel": "Was ist eine Potenz?",
    "lernziele": ["M1K2-2a-1"],
    "uebungen": ["2a-berechnen", "2a-als-potenz"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Eine Potenz ist die Kurzschreibweise für eine Multiplikation mit lauter gleichen Faktoren. "
                "Die Hochzahl zählt die Faktoren – sie wird nicht mit der Basis multipliziert.",
    "merksatz": "aⁿ = a · a · … · a (n gleiche Faktoren). a ist die Basis, n die Hochzahl.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Was ist eine Potenz?")
        X = 3.4
        ZEILEN = [(1.7, "2", 2), (0.5, r"2 \cdot 2", 4), (-0.9, r"2 \cdot 2 \cdot 2", 8)]

        def punkte(n, y):
            g = VGroup()
            for i in range(n):
                x = -3.6 + i * 0.42 + (i // 2) * 0.12 + (i // 4) * 0.2
                g.add(Dot(V(x, y), radius=0.15, color=BLAU))
            return g

        # 1 — verdoppeln
        terme = [formel(t, 40).move_to(V(-5.4, y)) for y, t, _ in ZEILEN]
        reihen = [punkte(n, y) for y, _, n in ZEILEN]
        werte = [formel("= " + str(n), 40).next_to(r, RIGHT, buff=0.35) for r, (_, _, n) in zip(reihen, ZEILEN)]
        self.schritt("Immer wieder mal 2: aus 2 werden 4, aus 4 werden 8.")
        for t, r, w in zip(terme, reihen, werte):
            self.play(Write(t), FadeIn(r, lag_ratio=0.15), run_time=1.1)
            self.play(FadeIn(w), run_time=0.5)
        self.pause(2)

        # 2 — Kurzschreibweise
        lang = formel(r"2 \cdot 2 \cdot 2", 56).move_to(V(X - 1.1, 1.8))
        kurz = MathTex("=", "2", "^3", font_size=72).next_to(lang, RIGHT, buff=0.3)
        self.schritt("Dreimal derselbe Faktor: Dafür gibt es eine Kurzschreibweise, die Potenz 2³.")
        self.play(TransformFromCopy(terme[2], lang))
        self.play(Write(kurz))
        self.pause(2.5)

        # 3 — Basis und Hochzahl
        basis = Text("Basis", font_size=28, color=BLAU).move_to(V(X + 0.4, 0.4))
        hoch = Text("Hochzahl", font_size=28, color=ROT).move_to(V(X + 2.3, 2.75))
        p1 = Arrow(basis.get_top(), kurz[1].get_bottom(), buff=0.12, color=BLAU, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        p2 = Arrow(hoch.get_left(), kurz[2].get_right(), buff=0.12, color=ROT, stroke_width=4, max_tip_length_to_length_ratio=0.2)
        self.schritt("Die Basis 2 ist der Faktor. Die Hochzahl 3 sagt, wie oft er vorkommt.")
        self.play(kurz[1].animate.set_color(BLAU), FadeIn(basis), GrowArrow(p1))
        self.play(kurz[2].animate.set_color(ROT), FadeIn(hoch), GrowArrow(p2))
        self.pause(2.5)

        # 4 — nicht 2 · 3
        wert = formel(r"2^3 = 8", 56).move_to(V(X - 0.3, -0.7))
        falsch = formel(r"2 \cdot 3 = 6", 44, color=GRAU).move_to(V(X + 2.3, -0.7))
        kreuz = streichen(falsch)
        self.schritt("2³ = 8. Achtung: Das ist nicht 2 · 3! Die Hochzahl zählt nur die Faktoren.")
        self.play(Write(wert), Indicate(reihen[2], color=ROT, scale_factor=1.1))
        self.play(FadeIn(falsch))
        self.play(Create(kreuz))
        self.pause(3)

        # 5 — weitere Beispiele
        b1 = formel(r"5^2 = 5 \cdot 5 = 25", 42).move_to(V(-3.6, -2.1))
        b2 = formel(r"10^4 = 10 \cdot 10 \cdot 10 \cdot 10 = 10\,000", 42).move_to(V(X - 0.3, -2.1))
        self.schritt("Genauso: 5² hat zwei Faktoren 5, und 10⁴ hat vier Faktoren 10.")
        self.play(Write(b1))
        self.play(Write(b2))
        self.pause(3)

        # 6 — Merksatz
        merk = formel(r"a^n = \underbrace{a \cdot a \cdot \ldots \cdot a}_{n\ \text{Faktoren}}", 46).move_to(V(X + 0.3, -0.9))
        self.schritt("Allgemein: aⁿ ist das Produkt aus n gleichen Faktoren a.")
        self.play(FadeOut(wert, falsch, kreuz), FadeIn(merk))
        self.merksatz(merk)
        self.pause(3.5)
