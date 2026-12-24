from matheo_stil import *

META = {
    "id": "koordinaten-ablesen",
    "titel": "Punkte im Koordinatensystem – erst x, dann y",
    "lernziele": ["M1K6-6b-1"],
    "uebungen": ["6b-read", "6b-quad", "bw-koord-1"],
    "kernidee": "Ein Punkt wird mit zwei Zahlen beschrieben: Zuerst die x-Koordinate (waagrecht, rechts/links), "
                "dann die y-Koordinate (senkrecht, oben/unten). Negative Zahlen gehen nach links oder unten.",
    "merksatz": "Erst x (waagrecht), dann y (senkrecht): P(x | y).",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Punkte im Koordinatensystem")
        X = 3.9
        ax = Axes(x_range=[-4, 4, 1], y_range=[-3, 3, 1], x_length=6.4, y_length=4.8, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 3, "include_numbers": False}
                  ).move_to(V(-2.8, -0.1))
        gitter = VGroup(*[Line(ax.c2p(x, -3), ax.c2p(x, 3), color="#DDD5C4", stroke_width=1.5) for x in range(-4, 5)],
                        *[Line(ax.c2p(-4, y), ax.c2p(4, y), color="#DDD5C4", stroke_width=1.5) for y in range(-3, 4)])
        zahlen = VGroup(*[formel(str(x), 24).next_to(ax.c2p(x, 0), DOWN, 0.22) for x in range(-4, 5) if x],
                        *[formel(str(y), 24).next_to(ax.c2p(0, y), LEFT, 0.22) for y in range(-3, 4) if y])
        zahlen[1].shift(LEFT * 0.3)      # −3: Platz für den Pfeil nach unten
        lx = formel("x", 34).next_to(ax.c2p(4, 0), RIGHT, 0.15)
        ly = formel("y", 34).next_to(ax.c2p(0, 3), UP, 0.1)

        # 1
        self.schritt("Das Koordinatensystem hat zwei Achsen: x geht waagrecht, y geht senkrecht.")
        self.play(FadeIn(gitter), Create(ax), FadeIn(zahlen), Write(lx), Write(ly))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Punkt P(3 | 2) einzeichnen. Zuerst 3 nach rechts …")
        o = ax.c2p(0, 0)
        p1 = Arrow(o, ax.c2p(3, 0), buff=0, color=BLAU, stroke_width=6, tip_length=0.2)
        self.play(GrowArrow(p1))
        self.pause(1.0)

        # 3
        self.schritt("… dann 2 nach oben. Dort liegt P.")
        p2 = Arrow(ax.c2p(3, 0), ax.c2p(3, 2), buff=0, color=ROT, stroke_width=6, tip_length=0.2)
        self.play(GrowArrow(p2))
        P = punkt(ax.c2p(3, 2), TINTE, 0.1)
        self.play(FadeIn(P), Write(formel("P(3\\,|\\,2)", 32).next_to(ax.c2p(3, 2), UR, 0.08)))
        f1 = MathTex("P(", "3", "\\,|\\,", "2", ")", font_size=46).move_to(V(X, 2.0))
        f1[1].set_color(BLAU)
        f1[3].set_color(ROT)
        self.play(Write(f1))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 2: Minus heisst nach links oder nach unten. Hier liegt Q(−3 | −2).")
        q1 = Arrow(o, ax.c2p(-3, 0), buff=0, color=BLAU, stroke_width=6, tip_length=0.2)
        q2 = Arrow(ax.c2p(-3, 0), ax.c2p(-3, -2), buff=0, color=ROT, stroke_width=6, tip_length=0.2)
        self.play(GrowArrow(q1))
        self.play(GrowArrow(q2))
        self.play(FadeIn(punkt(ax.c2p(-3, -2), TINTE, 0.1)),
                  Write(formel("Q(-3\\,|\\,{-2})", 32).next_to(ax.c2p(-3, -2), DOWN, 0.12)))
        self.pause(2.0)

        # 5
        self.schritt("Schritt 3: Ablesen geht umgekehrt. R liegt 2 nach links und 1 nach oben: R(−2 | 1).")
        R = ax.c2p(-2, 1)
        self.play(FadeIn(punkt(R, VIOLETT, 0.11)))
        h1 = DashedLine(R, ax.c2p(-2, 0), color=VIOLETT, stroke_width=3)
        h2 = DashedLine(R, ax.c2p(0, 1), color=VIOLETT, stroke_width=3)
        self.play(Create(h1), Create(h2))
        self.play(Write(formel("R({-2}\\,|\\,1)", 32, color=VIOLETT).next_to(R, UL, 0.08)))
        self.pause(2.5)

        # 6
        m = Text("Erst x (waagrecht),\ndann y (senkrecht)", font_size=30).move_to(V(X, 0.2))
        self.schritt("Merke: Zuerst x, also waagrecht. Dann y, also senkrecht.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
