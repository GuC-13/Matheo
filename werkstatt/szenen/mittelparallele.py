from matheo_stil import *

META = {
    "id": "mittelparallele",
    "titel": "Die Mittelparallele – genau in der Mitte zwischen zwei Parallelen",
    "lernziele": ["M1K1-1c-5"],
    "uebungen": ["1c-konstruktion"],
    "kernidee": "Senkrecht von einer Parallelen zur anderen eine Strecke ziehen, ihren Mittelpunkt bestimmen und "
                "durch diesen eine Parallele zeichnen. Jeder Punkt darauf ist von beiden Geraden gleich weit weg.",
    "merksatz": "Die Mittelparallele ist von beiden Parallelen überall gleich weit weg.",
}

YG, YH = 1.5, -1.7
X0, X1 = -6.2, 0.8


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Mittelparallele")
        X = 3.7
        g = Line(V(X0, YG), V(X1, YG), color=TINTE, stroke_width=4)
        h = Line(V(X0, YH), V(X1, YH), color=TINTE, stroke_width=4)
        lab = VGroup(formel("g", 36).move_to(V(X1 + 0.3, YG)), formel("h", 36).move_to(V(X1 + 0.3, YH)))

        # 1
        self.schritt("Die Geraden g und h sind parallel. Wir suchen die Linie genau in der Mitte.")
        self.play(Create(g), Create(h), Write(lab))
        self.pause(2.0)

        # 2
        xa = -4.6
        A, B = V(xa, YG), V(xa, YH)
        ab = Line(A, B, color=VIOLETT, stroke_width=4)
        self.schritt("Schritt 1: Eine Strecke senkrecht von g nach h zeichnen.")
        self.play(Create(ab))
        self.play(Create(rechter_winkel(B, B + V(1, 0), A, 0.25)))
        self.play(Write(formel("A", 32).move_to(A + V(-0.3, 0.3))), Write(formel("B", 32).move_to(B + V(-0.3, -0.3))))
        self.pause(2.0)

        # 3
        M = (A + B) / 2
        self.schritt("Schritt 2: Den Mittelpunkt M dieser Strecke bestimmen.")
        b1 = Arc(radius=2.0, start_angle=-PI / 6 - 0.0, angle=PI / 3, arc_center=A + V(0, 0), color=GRAU, stroke_width=3)
        b1 = Arc(radius=2.0, start_angle=-PI / 2 - 0.9, angle=1.8, arc_center=A, color=GRAU, stroke_width=3)
        b2 = Arc(radius=2.0, start_angle=PI / 2 - 0.9, angle=1.8, arc_center=B, color=GRAU, stroke_width=3)
        self.play(Create(b1), Create(b2))
        self.play(FadeIn(punkt(M, ROT, 0.1)), Write(formel("M", 34, color=ROT).move_to(M + V(0.4, -0.32))))
        self.pause(2.0)

        # 4
        m = Line(V(X0, M[1]), V(X1, M[1]), color=ROT, stroke_width=5)
        self.schritt("Schritt 3: Durch M eine Parallele zu g zeichnen. Das ist die Mittelparallele m.")
        self.play(Create(m), run_time=1.5)
        self.play(Write(formel("m", 36, color=ROT).move_to(V(X1 + 0.3, M[1]))))
        self.pause(2.0)

        # 5
        P = V(-1.2, M[1])
        d1 = DoubleArrow(P, V(-1.2, YG), buff=0, color=GRUEN, stroke_width=4, tip_length=0.2)
        d2 = DoubleArrow(P, V(-1.2, YH), buff=0, color=GRUEN, stroke_width=4, tip_length=0.2)
        self.schritt("Egal wo du auf m bist: Der Abstand zu g und zu h ist immer gleich gross.")
        self.play(FadeIn(punkt(P, TINTE, 0.08)), GrowFromCenter(d1), GrowFromCenter(d2))
        t = Text("Anwendung:\nMittellinie einer Strasse,\nWeg zwischen zwei Mauern", font_size=26).move_to(V(X, 1.2))
        self.play(FadeIn(t))
        self.pause(3.0)

        # 6
        mk = Text("Die Mittelparallele ist\nvon beiden Parallelen\nüberall gleich weit weg.", font_size=28).move_to(V(X, -1.3))
        self.schritt("Merke: Die Mittelparallele ist von beiden Parallelen überall gleich weit weg.")
        self.play(FadeIn(mk))
        self.merksatz(mk, GRUEN)
        self.pause(3.5)
