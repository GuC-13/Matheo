from matheo_stil import *

META = {
    "id": "brueche-ordnen",
    "titel": "Brüche ordnen – gleichnamig machen",
    "lernziele": ["M2K1-1a-3"],
    "uebungen": ["m2-1a-comp", "m2-1a-strahl"],
    "kernidee": "Um Brüche zu vergleichen, macht man sie gleichnamig: Alle bekommen denselben Nenner. Dann muss "
                "man nur noch die Zähler vergleichen.",
    "merksatz": "Gleicher Nenner → der grössere Zähler gewinnt.",
}

B = [(2, 3, BLAU), (3, 4, GRUEN), (5, 8, VIOLETT)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Brüche ordnen")
        X = 3.2

        # 1
        self.schritt("Welcher Bruch ist am grössten: zwei Drittel, drei Viertel oder fünf Achtel?")
        br = VGroup(*[MathTex(r"\frac{%d}{%d}" % (z, n), font_size=52, color=f) for z, n, f in B]).arrange(RIGHT, buff=1.0).move_to(V(-3.4, 2.15))
        self.play(Write(br))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Einen gemeinsamen Nenner suchen. 24 geht durch 3, 4 und 8.")
        hn = formel(r"\text{gemeinsamer Nenner: } 24", 40).move_to(V(X, 2.0))
        self.play(Write(hn))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Alle Brüche erweitern, bis unten 24 steht.")
        erw = VGroup(MathTex(r"\frac{2}{3} = \frac{16}{24}", font_size=42, color=BLAU),
                     MathTex(r"\frac{3}{4} = \frac{18}{24}", font_size=42, color=GRUEN),
                     MathTex(r"\frac{5}{8} = \frac{15}{24}", font_size=42, color=VIOLETT)).arrange(RIGHT, buff=0.5).move_to(V(-2.9, 0.7))
        self.play(LaggedStart(*[Write(e) for e in erw], lag_ratio=0.6))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Jetzt nur noch die Zähler vergleichen: 15 < 16 < 18.")
        balken = VGroup()
        for i, (z, f) in enumerate(((15, VIOLETT), (16, BLAU), (18, GRUEN))):
            r = Rectangle(width=z * 0.22, height=0.4, stroke_width=0, fill_color=f, fill_opacity=0.7)
            r.move_to(V(-6.0 + z * 0.11, -0.6 - 0.6 * i))
            balken.add(r)
        rahmen = VGroup(*[Rectangle(width=24 * 0.22, height=0.4, color=TINTE, stroke_width=2).move_to(V(-6.0 + 24 * 0.11, -0.6 - 0.6 * i)) for i in range(3)])
        self.play(Create(rahmen), LaggedStart(*[GrowFromEdge(b, LEFT) for b in balken], lag_ratio=0.4))
        o = MathTex(r"\frac{5}{8} < \frac{2}{3} < \frac{3}{4}", font_size=54).move_to(V(X, 0.6))
        self.play(Write(o))
        self.pause(2.5)

        # 5
        m = Text("Gleicher Nenner →\nder grössere Zähler gewinnt", font_size=28).move_to(V(X, -1.4))
        self.schritt("Merke: Bei gleichem Nenner ist der Bruch mit dem grösseren Zähler grösser.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
