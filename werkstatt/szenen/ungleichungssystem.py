from matheo_stil import *

META = {
    "id": "ungleichungssystem-grafisch",
    "titel": "Ungleichungssysteme grafisch lösen",
    "lernziele": ["M3K7-7b-5"],
    "uebungen": ["m3-7b-1", "m3-7b-text"],
    "kernidee": "Jede Ungleichung erlaubt eine Halbebene auf einer Seite ihrer Randgeraden. Wo sich alle erlaubten "
                "Bereiche überlappen, liegen die Lösungen. Bei Anzahlen zählen nur die Gitterpunkte darin.",
    "merksatz": "Jede Ungleichung: Randgerade + Seite. Lösung = Überlappung aller Bereiche.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ungleichungssystem grafisch")
        ax = Axes(x_range=[0, 7, 1], y_range=[0, 7, 1], x_length=4.6, y_length=4.6, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 2}).move_to(V(-3.3, -0.3))
        xl = VGroup(*[formel(str(i), 22).next_to(ax.c2p(i, 0), DOWN, 0.12) for i in range(1, 7)])
        yl = VGroup(*[formel(str(i), 22).next_to(ax.c2p(0, i), LEFT, 0.12) for i in range(1, 7)])
        X = 3.3

        # 1
        self.schritt("Fest: höchstens 6 Kuchen, mindestens 1 Apfelkuchen (x) und 2 Schokokuchen (y).")
        u = VGroup(formel(r"x + y \le 6", 38, color=BLAU), formel(r"x \ge 1", 38, color=ROT), formel(r"y \ge 2", 38, color=VIOLETT)
                   ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(V(X, 1.6))
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(u))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Für jede Ungleichung die Randgerade zeichnen.")
        g1 = Line(ax.c2p(0, 6), ax.c2p(6, 0), color=BLAU, stroke_width=4)
        g2 = Line(ax.c2p(1, 0), ax.c2p(1, 7), color=ROT, stroke_width=4)
        g3 = Line(ax.c2p(0, 2), ax.c2p(7, 2), color=VIOLETT, stroke_width=4)
        self.play(Create(g1))
        self.play(Create(g2))
        self.play(Create(g3))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Die richtige Seite wählen: unter der blauen, rechts der roten, über der violetten.")
        feld = Polygon(ax.c2p(1, 2), ax.c2p(4, 2), ax.c2p(1, 5), stroke_width=0, fill_color=GRUEN, fill_opacity=0.4)
        self.play(FadeIn(feld))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Nur ganze Kuchen: Die Gitterpunkte im grünen Dreieck sind die Lösungen.")
        pts = [(x, y) for x in range(1, 7) for y in range(2, 7) if x + y <= 6]
        self.play(LaggedStart(*[FadeIn(punkt(ax.c2p(x, y), TINTE, 0.08)) for x, y in pts], lag_ratio=0.1))
        self.play(FadeIn(Text(f"{len(pts)} Möglichkeiten", font_size=28, color=GRUEN).move_to(V(X, -0.3))))
        self.pause(2.0)

        # 5
        m = Text("Randgerade + richtige Seite\nLösung = Überlappung", font_size=26).move_to(V(X, -1.6))
        self.schritt("Merke: Die Lösungen liegen dort, wo alle erlaubten Bereiche überlappen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
