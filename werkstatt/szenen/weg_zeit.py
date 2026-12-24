from matheo_stil import *

META = {
    "id": "weg-zeit-graph",
    "titel": "Weg-Zeit-Graphen lesen – steigen, waagrecht, fallen",
    "lernziele": ["M2K3-3a-3", "M2K3-3a-4", "M3K1-1a-5"],
    "uebungen": ["m2-3a-wegzeit", "m2-3a-weggeschichte"],
    "kernidee": "Im Weg-Zeit-Graphen zeigt die Höhe, wie weit man von zu Hause weg ist. Steigt der Graph, entfernt "
                "man sich; je steiler, desto schneller. Waagrecht heisst Pause. Fällt er, kommt man zurück.",
    "merksatz": "Steil = schnell. Waagrecht = Pause. Fallend = zurück.",
}

PKT = [(0, 0), (20, 3), (30, 3), (40, 6), (70, 0)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Weg-Zeit-Graphen lesen")
        ax = Axes(x_range=[0, 75, 10], y_range=[0, 7, 1], x_length=8.0, y_length=4.0, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 3}).move_to(V(-2.2, 0.0))
        zx = VGroup(*[formel(str(i), 28).next_to(ax.c2p(i, 0), DOWN, 0.22) for i in range(0, 80, 10)])
        zy = VGroup(*[formel(str(i), 28).next_to(ax.c2p(0, i), LEFT, 0.22) for i in range(0, 8, 2)])
        lx = Text("Zeit (min)", font_size=20).next_to(ax.c2p(75, 0), DOWN, 0.6)
        ly = Text("Weg (km)", font_size=20).next_to(ax.c2p(0, 7), UP, 0.1)
        st = [Line(ax.c2p(*PKT[i]), ax.c2p(*PKT[i + 1]), stroke_width=6) for i in range(4)]
        farben = [BLAU, GRAU, VIOLETT, GRUEN]
        X = 4.6

        # 1
        self.schritt("Eine Velotour. Nach oben steht, wie weit man von zu Hause weg ist.")
        self.play(Create(ax), FadeIn(zx), FadeIn(zy), FadeIn(lx), FadeIn(ly))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Der Graph steigt. In 20 Minuten fährt man 3 km weit weg.")
        self.play(Create(st[0].set_color(farben[0])))
        t1 = Text("fahren", font_size=24, color=BLAU).move_to(V(X, 1.8))
        self.play(FadeIn(t1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Waagrecht heisst: Der Weg ändert sich nicht. 10 Minuten Pause.")
        self.play(Create(st[1].set_color(farben[1])))
        t2 = Text("Pause", font_size=24, color=GRAU).move_to(V(X, 1.2))
        self.play(FadeIn(t2))
        self.pause(1.5)

        # 4
        self.schritt("Dann 3 km in nur 10 Minuten: Der Graph ist steiler. Steil heisst schneller.")
        self.play(Create(st[2].set_color(farben[2])))
        t3 = Text("schneller fahren", font_size=24, color=VIOLETT).move_to(V(X, 0.6))
        self.play(FadeIn(t3))
        self.pause(1.5)

        # 5
        self.schritt("Schritt 3: Der Graph fällt bis auf 0. Man fährt zurück nach Hause.")
        self.play(Create(st[3].set_color(farben[3])))
        t4 = Text("zurück nach Hause", font_size=24, color=GRUEN).move_to(V(X, 0.0))
        self.play(FadeIn(t4))
        self.pause(2.0)

        # 6
        m = Text("steil = schnell\nwaagrecht = Pause\nfallend = zurück", font_size=28).move_to(V(X, -1.5))
        self.schritt("Merke: Steil heisst schnell, waagrecht heisst Pause, fallend heisst zurück.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
