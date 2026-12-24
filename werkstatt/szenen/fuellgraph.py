from matheo_stil import *

META = {
    "id": "fuellgraph",
    "titel": "Füllgraphen – wie schnell steigt das Wasser?",
    "lernziele": ["M2K3-3a-2"],
    "uebungen": ["m2-3a-fuell", "m2-3a-typ", "m2-3a-1"],
    "kernidee": "Fliesst gleichmässig Wasser in ein Gefäss, steigt der Pegel in schmalen Teilen schnell (steiler "
                "Graph) und in breiten Teilen langsam (flacher Graph). Ein gerades Gefäss gibt eine Gerade.",
    "merksatz": "Schmal → steil. Breit → flach. Gerades Gefäss → gerade Linie.",
}


def graph_achsen(x0):
    ax = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=2.6, y_length=2.6, tips=False,
              axis_config={"color": TINTE, "stroke_width": 3, "include_ticks": False}).move_to(V(x0, -1.0))
    return ax


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Füllgraphen")
        # Gefäss 1: Zylinder
        g1 = VGroup(Line(V(-5.6, 2.3), V(-5.6, 0.6)), Line(V(-5.6, 0.6), V(-4.4, 0.6)), Line(V(-4.4, 0.6), V(-4.4, 2.3))).set_stroke(TINTE, 4)
        # Gefäss 2: unten breit, oben schmal
        g2 = VGroup(Line(V(-1.2, 0.6), V(0.8, 0.6)), Line(V(-1.2, 0.6), V(-1.2, 1.5)), Line(V(0.8, 0.6), V(0.8, 1.5)),
                    Line(V(-1.2, 1.5), V(-0.4, 1.5)), Line(V(0.8, 1.5), V(0.0, 1.5)),
                    Line(V(-0.4, 1.5), V(-0.4, 2.3)), Line(V(0.0, 1.5), V(0.0, 2.3))).set_stroke(TINTE, 4)
        ax1, ax2 = graph_achsen(-5.0), graph_achsen(-0.2)
        lab = VGroup(*[VGroup(Text("Zeit", font_size=18).next_to(a.c2p(4, 0), DOWN, 0.12),
                              Text("Höhe", font_size=18).next_to(a.c2p(0, 4), UP, 0.08)) for a in (ax1, ax2)])

        # 1
        self.schritt("In zwei Gefässe fliesst gleichmässig Wasser. Der Graph zeigt, wie hoch das Wasser steht.")
        self.play(Create(g1), Create(g2), Create(ax1), Create(ax2), FadeIn(lab))
        self.pause(2.0)

        # 2
        w1 = Rectangle(width=1.2, height=0.01, stroke_width=0, fill_color=BLAU, fill_opacity=0.6).move_to(V(-5.0, 0.6), aligned_edge=DOWN)
        z1 = Rectangle(width=1.2, height=1.6, stroke_width=0, fill_color=BLAU, fill_opacity=0.6).move_to(V(-5.0, 0.6), aligned_edge=DOWN)
        k1 = Line(ax1.c2p(0, 0), ax1.c2p(4, 4), color=BLAU, stroke_width=5)
        self.schritt("Schritt 1: Ein gerades Gefäss. Das Wasser steigt immer gleich schnell: Der Graph ist eine Gerade.")
        self.add(w1)
        self.play(Transform(w1, z1), Create(k1), run_time=3.0, rate_func=linear)
        self.pause(1.5)

        # 3
        unten = Rectangle(width=2.0, height=0.9, stroke_width=0, fill_color=ROT, fill_opacity=0.5).move_to(V(-0.2, 0.6), aligned_edge=DOWN)
        oben = Rectangle(width=0.4, height=0.8, stroke_width=0, fill_color=ROT, fill_opacity=0.5).move_to(V(-0.2, 1.5), aligned_edge=DOWN)
        k2a = Line(ax2.c2p(0, 0), ax2.c2p(3.4, 2.12), color=ROT, stroke_width=5)
        k2b = Line(ax2.c2p(3.4, 2.12), ax2.c2p(4, 4), color=ROT, stroke_width=5)
        self.schritt("Schritt 2: Unten ist das Gefäss breit. Das Wasser steigt langsam – der Graph ist flach.")
        self.play(GrowFromEdge(unten, DOWN), Create(k2a), run_time=3.0, rate_func=linear)
        self.pause(1.0)

        # 4
        self.schritt("Schritt 3: Oben ist es schmal. Das Wasser steigt schnell – der Graph wird steil.")
        self.play(GrowFromEdge(oben, DOWN), Create(k2b), run_time=1.2, rate_func=linear)
        self.play(Indicate(k2b, color=ROT))
        self.pause(2.0)

        # 5
        m = Text("schmal → steil\nbreit → flach", font_size=32).move_to(V(4.4, 0.2))
        self.schritt("Merke: Schmaler Teil heisst steiler Graph, breiter Teil heisst flacher Graph.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
