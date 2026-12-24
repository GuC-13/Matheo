from matheo_stil import *

META = {
    "id": "trendgerade",
    "titel": "Eine Trendgerade durch eine Punktwolke legen",
    "lernziele": ["M3K1-1b-4"],
    "uebungen": ["m3-1a-1", "m3-1a-graph-m"],
    "kernidee": "Liegen Messpunkte ungefähr auf einer Linie, legt man von Auge eine Trendgerade hindurch: etwa gleich "
                "viele Punkte darüber wie darunter. Die Gerade geht durch den Mittelpunkt (Durchschnitt aller x, "
                "Durchschnitt aller y). Mit ihr kann man Werte schätzen.",
    "merksatz": "Trendgerade: durch den Mittelpunkt, etwa gleich viele Punkte darüber und darunter.",
}

P = [(1, 2), (2, 5), (3, 4), (4, 7), (5, 6), (6, 9), (7, 9)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Trendgerade")
        ax = Axes(x_range=[0, 9, 1], y_range=[0, 12, 2], x_length=6, y_length=4.4, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 2}).move_to(V(-2.8, -0.2))
        xl = VGroup(*[formel(str(i), 22).next_to(ax.c2p(i, 0), DOWN, 0.22) for i in range(1, 9)])
        yl = VGroup(*[formel(str(i), 22).next_to(ax.c2p(0, i), LEFT, 0.22) for i in range(2, 13, 2)])
        X = 3.6

        # 1
        self.schritt("Sieben Kinder: Lernzeit (x, Stunden) und Punkte im Test (y).")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        pts = VGroup(*[punkt(ax.c2p(x, y), BLAU, 0.09) for x, y in P])
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.15))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Den Mittelpunkt berechnen: Durchschnitt aller x und aller y.")
        f1 = formel(r"\bar x = 28 : 7 = 4", 38).move_to(V(X, 2.0))
        f2 = formel(r"\bar y = 42 : 7 = 6", 38).move_to(V(X, 1.2))
        self.play(Write(f1))
        self.play(Write(f2))
        M = punkt(ax.c2p(4, 6), ROT, 0.13)
        self.play(FadeIn(M, scale=2), FadeIn(formel("M(4|6)", 28, color=ROT).next_to(M, UL, 0.1)))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Eine Gerade durch M legen – etwa gleich viele Punkte darüber und darunter.")
        g = Line(ax.c2p(0, 2), ax.c2p(8.5, 10.5), color=GRUEN, stroke_width=5)
        self.play(Create(g))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Schätzen: Wer 8 Stunden lernt, erreicht etwa 10 Punkte.")
        d1 = DashedLine(ax.c2p(8, 0), ax.c2p(8, 10), color=VIOLETT)
        d2 = DashedLine(ax.c2p(8, 10), ax.c2p(0, 10), color=VIOLETT)
        self.play(Create(d1), Create(d2))
        self.play(FadeIn(formel(r"x = 8 \Rightarrow y \approx 10", 36, color=VIOLETT).move_to(V(X, 0.1))))
        self.pause(2.0)

        # 5
        m = Text("Trendgerade:\ndurch den Mittelpunkt,\netwa gleich viele Punkte\ndarüber und darunter", font_size=26).move_to(V(X + 0.3, -1.6))
        self.schritt("Merke: Die Trendgerade geht durch den Mittelpunkt der Punktwolke.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
