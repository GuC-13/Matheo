from matheo_stil import *

META = {
    "id": "schwerpunkt-dreieck",
    "titel": "Der Schwerpunkt eines Dreiecks – Schwerlinien und 2 : 1",
    "lernziele": ["M1K7-7c-5"],
    "uebungen": [],
    "kernidee": "Eine Schwerlinie verbindet eine Ecke mit der Mitte der Gegenseite. Die drei Schwerlinien schneiden "
                "sich im Schwerpunkt S. S teilt jede Schwerlinie im Verhältnis 2 : 1 – das längere Stück liegt bei der Ecke.",
    "merksatz": "Schwerlinie: Ecke → Mitte der Gegenseite. S teilt sie 2 : 1.",
}

A, B, C = V(-5.8, -1.9), V(-0.4, -1.6), V(-3.0, 2.0)
S = (A + B + C) / 3


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Schwerpunkt im Dreieck")
        X = 3.6
        dr = Polygon(A, B, C, color=TINTE, stroke_width=4, fill_color=GELB, fill_opacity=0.25)
        lab = VGroup(formel("A", 32).next_to(A, DL, 0.08), formel("B", 32).next_to(B, DR, 0.08),
                     formel("C", 32).next_to(C, UP, 0.1))

        # 1
        self.schritt("Auf welchem Punkt könnte man das Dreieck auf einer Bleistiftspitze balancieren?")
        self.play(Create(dr), Write(lab))
        self.pause(2.0)

        # 2
        Mc, Ma, Mb = (A + B) / 2, (B + C) / 2, (A + C) / 2
        self.schritt("Schritt 1: Die Mitte jeder Seite bestimmen.")
        self.play(*[FadeIn(punkt(m, ROT, 0.09)) for m in (Ma, Mb, Mc)])
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Jede Ecke mit der Mitte der Gegenseite verbinden. Das sind die Schwerlinien.")
        s = [Line(C, Mc, color=BLAU, stroke_width=4), Line(A, Ma, color=GRUEN, stroke_width=4),
             Line(B, Mb, color=VIOLETT, stroke_width=4)]
        for l in s:
            self.play(Create(l), run_time=0.9)
        self.play(FadeIn(punkt(S, TINTE, 0.11)), Write(formel("S", 34).move_to(S + V(0.3, -0.38))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: S teilt jede Schwerlinie im Verhältnis 2 : 1. Das lange Stück liegt bei der Ecke.")
        lang = Line(C, S, color=ROT, stroke_width=9)
        kurz = Line(S, Mc, color=GELB, stroke_width=9)
        self.play(Create(lang))
        self.play(Create(kurz))
        f = formel(r"\overline{CS} : \overline{SM} = 2 : 1", 40).move_to(V(X, 1.6))
        self.play(Write(f))
        self.pause(2.5)

        # 5
        m = Text("Schwerlinie: Ecke →\nMitte der Gegenseite.\nS teilt sie 2 : 1.", font_size=28).move_to(V(X, -0.3))
        self.schritt("Merke: Schwerlinien gehen von der Ecke zur Seitenmitte. Der Schwerpunkt S teilt sie 2 : 1.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
