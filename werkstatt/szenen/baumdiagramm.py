from matheo_stil import *

META = {
    "id": "baumdiagramm",
    "titel": "Baumdiagramm – Pfade malnehmen, Pfade addieren",
    "lernziele": ["M2K7-7a-2", "M2K7-7a-3"],
    "uebungen": ["m2-7a-mehrstufig", "m2-7c-pfad"],
    "kernidee": "Bei mehrstufigen Zufallsversuchen zeichnet man einen Baum. Entlang eines Pfades multipliziert man "
                "die Wahrscheinlichkeiten (Produktregel). Gehören mehrere Pfade zum Ereignis, addiert man sie (Summenregel). "
                "Ein Spiel ist fair, wenn alle die gleiche Gewinnchance haben.",
    "merksatz": "Entlang eines Pfades: mal. Mehrere Pfade: plus.",
}

S = V(-5.8, 0.1)


def ast(a, b, farbe, txt, oben=True):
    l = Line(a, b, color=farbe, stroke_width=4)
    t = MathTex(txt, font_size=34, color=farbe).move_to((a + b) / 2 + V(-0.3, 0.42 if oben else -0.42))
    return VGroup(l, t)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Das Baumdiagramm")
        X = 3.3
        A1, A2 = V(-3.6, 1.5), V(-3.6, -1.3)
        E = {"rr": V(-1.4, 2.2), "rb": V(-1.4, 0.8), "br": V(-1.4, -0.6), "bb": V(-1.4, -2.0)}

        # 1
        self.schritt("Im Sack: 2 rote, 1 blaue Kugel. Wir ziehen zweimal und legen zurück.")
        kugeln = VGroup(Dot(radius=0.18, color=ROT), Dot(radius=0.18, color=ROT), Dot(radius=0.18, color=BLAU)).arrange(RIGHT, buff=0.15).move_to(V(X, 2.2))
        self.play(FadeIn(kugeln), FadeIn(punkt(S, TINTE, 0.07)))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Erster Zug. Rot mit 2/3, blau mit 1/3.")
        self.play(Create(ast(S, A1, ROT, r"\frac{2}{3}")), Create(ast(S, A2, BLAU, r"\frac{1}{3}", False)))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Zweiter Zug – an jedem Ast nochmals verzweigen.")
        self.play(Create(ast(A1, E["rr"], ROT, r"\frac{2}{3}")), Create(ast(A1, E["rb"], BLAU, r"\frac{1}{3}", False)),
                  Create(ast(A2, E["br"], ROT, r"\frac{2}{3}")), Create(ast(A2, E["bb"], BLAU, r"\frac{1}{3}", False)))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Entlang eines Pfades malnehmen. Rot-rot: 2/3 mal 2/3 = 4/9.")
        werte = {"rr": r"\frac{4}{9}", "rb": r"\frac{2}{9}", "br": r"\frac{2}{9}", "bb": r"\frac{1}{9}"}
        lab = VGroup(*[MathTex(werte[k], font_size=36).next_to(p, RIGHT, 0.2) for k, p in E.items()])
        self.play(Write(lab[0]))
        self.play(*[Write(l) for l in lab[1:]])
        f1 = MathTex(r"P(rr) = \frac{2}{3}\cdot\frac{2}{3} = \frac{4}{9}", font_size=36, color=ROT).move_to(V(X, 1.3))
        self.play(Write(f1))
        self.pause(2.0)

        # 5
        self.schritt("Gleiche Farbe heisst: rot-rot oder blau-blau. Pfade addieren: 4/9 + 1/9 = 5/9.")
        f2 = MathTex(r"P(\text{gleich}) = \frac{4}{9} + \frac{1}{9} = \frac{5}{9}", font_size=36, color=GRUEN).move_to(V(X, 0.3))
        self.play(Write(f2))
        self.pause(2.0)

        # 6
        self.schritt("Gewinnt A bei gleicher Farbe und B sonst, ist das Spiel nicht fair: 5/9 gegen 4/9.")
        f3 = Text("5/9 ≠ 4/9 → nicht fair", font_size=28, color=VIOLETT).move_to(V(X, -0.55))
        self.play(FadeIn(f3))
        self.pause(2.0)

        # 7
        m = Text("Pfad entlang: mal\nmehrere Pfade: plus", font_size=28).move_to(V(X, -1.8))
        self.schritt("Merke: Entlang eines Pfades wird malgerechnet, mehrere Pfade werden addiert.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
