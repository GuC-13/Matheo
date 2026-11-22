from matheo_stil import *

META = {
    "id": "gleichungssystem-grafisch",
    "titel": "Gleichungssystem grafisch – der Schnittpunkt",
    "lernziele": ["M3K7-7b-2", "M3K7-7b-1"],
    "uebungen": ["m3-7b-1", "m3-1b-tabelle"],
    "kernidee": "Jede Gleichung mit x und y ist eine Gerade: Alle ihre Punkte sind Lösungen. "
                "Der Schnittpunkt liegt auf beiden Geraden – er löst beide Gleichungen gleichzeitig.",
    "merksatz": "Lösung des Gleichungssystems = Schnittpunkt der beiden Geraden.",
}

GOLD = "#C2850C"
O = V(-6.0, -2.3)
S = 0.72


def P(x, y):
    return O + V(x * S, y * S)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zwei Geraden, ein Treffpunkt")
        X = 3.4
        gitter = VGroup(*[Line(P(i, 0), P(i, 6.5), color="#DDD5C4", stroke_width=1.5) for i in range(1, 7)],
                        *[Line(P(0, j), P(6.5, j), color="#DDD5C4", stroke_width=1.5) for j in range(1, 7)])
        ax = VGroup(Arrow(P(0, 0), P(6.8, 0), buff=0, stroke_width=3, color=TINTE, tip_length=0.18),
                    Arrow(P(0, 0), P(0, 6.8), buff=0, stroke_width=3, color=TINTE, tip_length=0.18))
        zx = VGroup(*[formel(str(i), 24).move_to(P(i, 0) + V(0, -0.25)) for i in range(1, 7)])
        zy = VGroup(*[formel(str(j), 24).move_to(P(0, j) + V(-0.25, 0)) for j in range(1, 7)])
        g1 = formel(r"y = x + 1", 44, color=BLAU).move_to(V(X, 2.0))
        g2 = formel(r"y = -x + 5", 44, color=GRUEN).move_to(V(X, 1.2))

        # 1
        self.schritt("Zwei Gleichungen mit x und y. Welches Zahlenpaar passt zu beiden?")
        self.play(FadeIn(gitter), Create(ax), Write(zx), Write(zy))
        self.play(Write(g1), Write(g2))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: y = x + 1 als Gerade zeichnen. Punkte: (0 | 1), (1 | 2), (4 | 5) …")
        pk = VGroup(*[punkt(P(x, x + 1), BLAU, 0.08) for x in (0, 1, 4)])
        self.play(FadeIn(pk))
        l1 = Line(P(0, 1), P(5.5, 6.5), color=BLAU, stroke_width=5)
        self.play(Create(l1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: y = −x + 5 auch zeichnen. Punkte: (0 | 5), (1 | 4), (5 | 0) …")
        pk2 = VGroup(*[punkt(P(x, 5 - x), GRUEN, 0.08) for x in (0, 1, 5)])
        self.play(FadeIn(pk2))
        l2 = Line(P(0, 5), P(5.5, -0.5) + V(0, 0.36), color=GRUEN, stroke_width=5)
        l2 = Line(P(0, 5), P(5, 0), color=GRUEN, stroke_width=5)
        self.play(Create(l2))
        self.pause(2.0)

        # 4
        s = punkt(P(2, 3), ROT, 0.12)
        ls = formel(r"(2 \,|\, 3)", 38, color=ROT).move_to(P(2, 3) + V(0.75, 0.25))
        self.schritt("Schritt 3: Die Geraden kreuzen sich im Punkt (2 | 3). Er liegt auf beiden Geraden.")
        self.play(FadeIn(s), Write(ls))
        self.play(Create(DashedLine(P(2, 0), P(2, 3), color=ROT, stroke_width=3)), Create(DashedLine(P(0, 3), P(2, 3), color=ROT, stroke_width=3)))
        self.pause(2.5)

        # 5
        p1 = formel(r"3 = 2 + 1\ \checkmark", 40, color=BLAU).move_to(V(X, -0.1))
        p2 = formel(r"3 = -2 + 5\ \checkmark", 40, color=GRUEN).move_to(V(X, -0.9))
        self.schritt("Probe: x = 2 und y = 3 einsetzen. Beide Gleichungen stimmen!")
        self.play(Write(p1))
        self.play(Write(p2))
        self.pause(2.5)

        # 6
        l = formel(r"x = 2,\ y = 3", 48, color=ROT).move_to(V(X, -2.0))
        self.schritt("Merke: Die Lösung von zwei Gleichungen ist der Schnittpunkt der beiden Geraden.")
        self.play(Write(l))
        self.merksatz(l, ROT)
        self.pause(3.5)
