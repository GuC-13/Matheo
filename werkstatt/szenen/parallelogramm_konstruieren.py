from matheo_stil import *

META = {
    "id": "parallelogramm-konstruieren",
    "titel": "Ein Parallelogramm konstruieren – aus a, b und α",
    "lernziele": ["M1K7-7b-1"],
    "uebungen": ["7b-1", "7b-parallelo-tap"],
    "kernidee": "Seite a zeichnen, in A den Winkel α antragen und darauf b abmessen. Den vierten Punkt C findet man "
                "mit zwei Zirkelbögen: um B mit Radius b und um D mit Radius a.",
    "merksatz": "a zeichnen, α antragen, b abmessen, C mit zwei Zirkelbögen finden.",
}

K = 1.0
A = V(-5.6, -1.6)
B = A + V(4.0 * K, 0)
AL = 60 * DEGREES
D = A + 2.5 * K * V(np.cos(AL), np.sin(AL))
C = B + (D - A)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Parallelogramm konstruieren")
        X = 3.7
        geg = VGroup(formel(r"a = 4\text{ cm}", 38), formel(r"b = 2{,}5\text{ cm}", 38),
                     formel(r"\alpha = 60^\circ", 38)).arrange(DOWN, buff=0.25).move_to(V(X, 1.7))

        # 1
        self.schritt("Gegeben sind die Seiten a und b und der Winkel α.")
        self.play(Write(geg))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Die Seite a = AB zeichnen.")
        ab = Line(A, B, color=TINTE, stroke_width=5)
        self.play(Create(ab))
        self.play(Write(formel("A", 32).next_to(A, DL, 0.1)), Write(formel("B", 32).next_to(B, DR, 0.1)),
                  Write(formel("a", 32).next_to(ab, DOWN, 0.15)))
        self.pause(1.0)

        # 3
        self.schritt("Schritt 2: In A den Winkel 60° antragen und darauf b = 2,5 cm abmessen. So entsteht D.")
        strahl = Line(A, A + 3.4 * V(np.cos(AL), np.sin(AL)), color=GRAU, stroke_width=3)
        self.play(Create(strahl), Create(winkelbogen(A, B, D, 0.6, ROT)))
        self.play(Write(formel(r"60^\circ", 28, color=ROT).move_to(winkelmitte(A, B, D, 0.95))))
        ad = Line(A, D, color=TINTE, stroke_width=5)
        self.play(Create(ad), FadeIn(punkt(D, TINTE, 0.08)), Write(formel("D", 32).next_to(D, UL, 0.1)))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Zirkelbogen um B mit Radius b und um D mit Radius a. Wo sie sich kreuzen, liegt C.")
        b1 = Arc(radius=2.5 * K, start_angle=AL - 0.35, angle=0.7, arc_center=B, color=VIOLETT, stroke_width=3)
        b2 = Arc(radius=4.0 * K, start_angle=-0.18, angle=0.36, arc_center=D, color=VIOLETT, stroke_width=3)
        self.play(Create(b1))
        self.play(Create(b2))
        self.play(FadeIn(punkt(C, ROT, 0.1)), Write(formel("C", 32).next_to(C, UR, 0.1)))
        self.pause(1.5)

        # 5
        self.schritt("Jetzt B mit C und D mit C verbinden. Gegenüberliegende Seiten sind parallel und gleich lang.")
        self.play(Create(Line(B, C, color=TINTE, stroke_width=5)), Create(Line(D, C, color=TINTE, stroke_width=5)))
        fl = Polygon(A, B, C, D, stroke_width=0, fill_color=BLAU, fill_opacity=0.3)
        self.play(FadeIn(fl))
        self.pause(2.0)

        # 6
        m = Text("a zeichnen, α antragen,\nb abmessen, C mit\nzwei Zirkelbögen", font_size=28).move_to(V(X, -0.9))
        self.schritt("Merke: a zeichnen, α antragen, b abmessen, dann C mit zwei Zirkelbögen finden.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
