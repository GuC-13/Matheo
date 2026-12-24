from matheo_stil import *

META = {
    "id": "wertetabelle-graph",
    "titel": "Von der Wertetabelle zum Graphen",
    "lernziele": ["M2K3-3a-1", "M3K6-6a-8"],
    "uebungen": ["bw-koord-tap", "m3-1b-tabelle"],
    "kernidee": "Jede Spalte der Tabelle ist ein Wertepaar und wird ein Punkt im Koordinatensystem: x nach rechts, "
                "y nach oben. Verbindet man die Punkte, sieht man, wie sich die Grösse verändert.",
    "merksatz": "Jedes Wertepaar wird ein Punkt: x nach rechts, y nach oben.",
}

WERTE = [(0, 4), (1, 7), (2, 12), (3, 14), (4, 13), (5, 9)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Von der Tabelle zum Graphen")
        kopf = VGroup(Text("Zeit (h)", font_size=22), Text("Temp. (°C)", font_size=22)).arrange(DOWN, buff=0.35).move_to(V(-5.3, 2.05))
        zeilen = VGroup()
        for i, (x, y) in enumerate(WERTE):
            zeilen.add(VGroup(Text(str(x), font_size=26).move_to(V(-3.9 + 0.75 * i, 2.25)),
                              Text(str(y), font_size=26, color=ROT).move_to(V(-3.9 + 0.75 * i, 1.8))))
        rahmen = VGroup(Line(V(-6.3, 2.03), V(0.4, 2.03), color=GRAU), Line(V(-4.35, 2.5), V(-4.35, 1.55), color=GRAU))
        ax = Axes(x_range=[0, 5.5, 1], y_range=[0, 16, 4], x_length=6.5, y_length=3.1, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 3}).move_to(V(-2.6, -0.7))
        zx = VGroup(*[formel(str(i), 24).next_to(ax.c2p(i, 0), DOWN, 0.22) for i in range(6)])
        zy = VGroup(*[formel(str(i), 24).next_to(ax.c2p(0, i), LEFT, 0.22) for i in (4, 8, 12)])

        # 1
        self.schritt("Am Morgen wird jede Stunde die Temperatur gemessen und in eine Tabelle geschrieben.")
        self.play(FadeIn(kopf), Create(rahmen), FadeIn(zeilen))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Ein Koordinatensystem zeichnen: Zeit nach rechts, Temperatur nach oben.")
        self.play(Create(ax), FadeIn(zx), FadeIn(zy))
        self.play(FadeIn(Text("Zeit (h)", font_size=20).next_to(ax.c2p(5.5, 0), DOWN, 0.35)),
                  FadeIn(Text("°C", font_size=20).next_to(ax.c2p(0, 16), LEFT, 0.15)))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Jede Spalte wird ein Punkt. Zum Beispiel: nach 2 Stunden 12 Grad.")
        pkt = VGroup()
        for i, (x, y) in enumerate(WERTE):
            p = punkt(ax.c2p(x, y), ROT, 0.09)
            pkt.add(p)
            if i == 2:
                self.play(Indicate(zeilen[i]))
                self.play(Create(DashedLine(ax.c2p(x, 0), ax.c2p(x, y), color=GRAU)),
                          Create(DashedLine(ax.c2p(0, y), ax.c2p(x, y), color=GRAU)))
            self.play(FadeIn(p), run_time=0.4)
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Die Punkte verbinden. Jetzt sieht man: Erst wird es wärmer, dann wieder kühler.")
        kurve = VMobject(color=ROT, stroke_width=4).set_points_as_corners([ax.c2p(x, y) for x, y in WERTE])
        self.play(Create(kurve), run_time=2.0)
        self.pause(2.0)

        # 5
        m = Text("Jedes Wertepaar\nwird ein Punkt:\nx nach rechts,\ny nach oben", font_size=26).move_to(V(4.2, -0.6))
        self.schritt("Merke: Jedes Wertepaar wird ein Punkt. Zuerst nach rechts, dann nach oben.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
