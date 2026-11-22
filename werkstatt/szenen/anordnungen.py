from matheo_stil import *

META = {
    "id": "anordnungen-baum",
    "titel": "Wie viele Reihenfolgen gibt es? – mit dem Baum zählen",
    "lernziele": ["M3K9-9b-1"],
    "uebungen": ["m3-9b-1", "m2-7a-1"],
    "kernidee": "Für den ersten Platz gibt es 3 Möglichkeiten, für den zweiten nur noch 2, für den letzten 1. "
                "Der Baum zeigt alle Reihenfolgen: 3 · 2 · 1 = 6.",
    "merksatz": "Anzahl Reihenfolgen = Anzahl · (Anzahl − 1) · … · 1. Bei 3: 3 · 2 · 1 = 6.",
}

FARBE = {"A": ROT, "B": BLAU, "C": GRUEN}
X1, X2, X3, XB = -4.4, -2.7, -1.1, 0.4


def kind(b, p, r=0.24):
    c = Circle(radius=r, color=TINTE, stroke_width=2, fill_color=FARBE[b], fill_opacity=0.8).move_to(p)
    return VGroup(c, Text(b, font_size=22, color=PAPIER, weight=BOLD).move_to(p))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viele Reihenfolgen gibt es?")
        X = 4.1
        wurzel = Dot(V(-5.9, 0), radius=0.07)
        drei = VGroup(*[kind(b, V(-5.2 + 0.7 * i, 2.3)) for i, b in enumerate("ABC")])

        # 1
        self.schritt("Drei Kinder A, B und C stellen sich in eine Reihe. Wie viele Reihenfolgen gibt es?")
        self.play(FadeIn(drei))
        self.pause(2.5)

        # 2 – Platz 1
        y1 = {"A": 1.65, "B": 0.0, "C": -1.65}
        ebene1, aeste1 = {}, VGroup()
        self.schritt("Platz 1: Jedes der 3 Kinder kann vorne stehen. 3 Möglichkeiten.")
        self.play(FadeOut(drei), FadeIn(wurzel))
        for b in "ABC":
            l = Line(V(-5.9, 0), V(X1 - 0.24, y1[b]), stroke_width=3, color=GRAU)
            k = kind(b, V(X1, y1[b])); ebene1[b] = k
            self.play(Create(l), FadeIn(k), run_time=0.5)
            aeste1.add(l)
        p1 = Text("Platz 1", font_size=22, color=GRAU).move_to(V(X1, 2.55))
        z1 = formel("3", 50, color=BLAU).move_to(V(X - 1.4, 1.9))
        self.play(FadeIn(p1), Write(z1))
        self.pause(2.0)

        # 3 – Platz 2
        self.schritt("Platz 2: Ein Kind steht schon vorne. Es bleiben nur noch 2 Möglichkeiten.")
        ebene2 = []
        anims = []
        for b in "ABC":
            rest = [c for c in "ABC" if c != b]
            for j, c in enumerate(rest):
                y = y1[b] + (0.42 if j == 0 else -0.42)
                anims += [Create(Line(V(X1 + 0.24, y1[b]), V(X2 - 0.22, y), stroke_width=3, color=GRAU)), FadeIn(kind(c, V(X2, y), 0.22))]
                ebene2.append((b, c, y))
        self.play(LaggedStart(*anims, lag_ratio=0.1), run_time=2.0)
        p2 = Text("Platz 2", font_size=22, color=GRAU).move_to(V(X2, 2.55))
        z2 = formel(r"\cdot\ 2", 50, color=BLAU).move_to(V(X - 0.3, 1.9))
        self.play(FadeIn(p2), Write(z2))
        self.pause(2.0)

        # 4 – Platz 3
        self.schritt("Platz 3: Jetzt ist nur noch 1 Kind übrig. Es muss hinten stehen.")
        anims, reihen = [], VGroup()
        for b, c, y in ebene2:
            d = [e for e in "ABC" if e not in (b, c)][0]
            anims += [Create(Line(V(X2 + 0.22, y), V(X3 - 0.22, y), stroke_width=3, color=GRAU)), FadeIn(kind(d, V(X3, y), 0.22))]
            reihen.add(Text(b + c + d, font_size=26).move_to(V(XB + 0.3, y)))
        self.play(LaggedStart(*anims, lag_ratio=0.1), run_time=1.6)
        p3 = Text("Platz 3", font_size=22, color=GRAU).move_to(V(X3, 2.55))
        z3 = formel(r"\cdot\ 1", 50, color=BLAU).move_to(V(X + 0.8, 1.9))
        self.play(FadeIn(p3), Write(z3))
        self.pause(2.0)

        # 5 – zählen
        erg = formel(r"3 \cdot 2 \cdot 1 = 6", 54, color=ROT).move_to(V(X, 0.6))
        self.schritt("Am Ende jedes Astes steht eine Reihenfolge. Es sind 3 · 2 · 1 = 6.")
        self.play(LaggedStart(*[FadeIn(r) for r in reihen], lag_ratio=0.2), run_time=1.5)
        self.play(Write(erg))
        self.pause(2.5)

        # 6 – 4 Kinder
        vier = formel(r"4 \cdot 3 \cdot 2 \cdot 1 = 24", 42).move_to(V(X, -0.6))
        self.schritt("Bei 4 Kindern geht es genauso: 4 · 3 · 2 · 1 = 24 Reihenfolgen.")
        self.play(Write(vier))
        self.merksatz(erg)
        self.pause(3.5)
