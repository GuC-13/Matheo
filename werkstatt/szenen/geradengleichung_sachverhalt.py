from matheo_stil import *

META = {
    "id": "geradengleichung-sachverhalt",
    "titel": "Vom Sachverhalt zur Geradengleichung y = a · x",
    "lernziele": ["M3K1-1a-1"],
    "uebungen": ["m3-1a-gleichung", "m3-1a-graph-m", "m3-1a-1"],
    "kernidee": "Bei einer proportionalen Zuordnung ist y immer gleich viel mal x. Dieser Faktor a ist der Preis pro Einheit "
                "und gleichzeitig die Steigung der Geraden: y = a · x. Die Gerade geht durch den Nullpunkt.",
    "merksatz": "Proportional: y = a · x. a ist der Wert für 1 Einheit und die Steigung.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Geradengleichung aus einem Sachverhalt")
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 16, 4], x_length=5, y_length=4.2, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 2}).move_to(V(-3.4, -0.4))
        xl = VGroup(*[formel(str(i), 24).next_to(ax.c2p(i, 0), DOWN, 0.15) for i in range(1, 6)])
        yl = VGroup(*[formel(str(i), 24).next_to(ax.c2p(0, i), LEFT, 0.15) for i in range(4, 17, 4)])
        X = 3.2

        # 1
        self.schritt("1 kg Äpfel kostet 3 Franken. Wie lautet die Gleichung für den Preis?")
        tab = MathTex(r"\begin{array}{c|c|c|c|c} x\ (\text{kg}) & 1 & 2 & 3 & 4 \\ \hline y\ (\text{Fr.}) & 3 & 6 & 9 & 12 \end{array}",
                      font_size=36).move_to(V(X, 1.9))
        self.play(FadeIn(tab))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Der Preis ist immer 3-mal die Menge: y = 3 · x.")
        g = formel(r"y = 3 \cdot x", 54, color=BLAU).move_to(V(X, 0.6))
        self.play(Write(g))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Die Punkte liegen auf einer Geraden durch den Nullpunkt.")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl))
        pts = VGroup(*[punkt(ax.c2p(i, 3 * i), ROT, 0.08) for i in range(1, 5)])
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.25))
        lin = Line(ax.c2p(0, 0), ax.c2p(5, 15), color=BLAU, stroke_width=4)
        self.play(Create(lin))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Die 3 ist auch die Steigung: 1 nach rechts, 3 nach oben.")
        s1 = Line(ax.c2p(1, 3), ax.c2p(2, 3), color=GRUEN, stroke_width=5)
        s2 = Line(ax.c2p(2, 3), ax.c2p(2, 6), color=GRUEN, stroke_width=5)
        self.play(Create(s1), Create(s2), FadeIn(formel("3", 30, color=GRUEN).next_to(s2, RIGHT, 0.1)))
        self.pause(2.0)

        # 5
        self.schritt("Birnen für 4 Fr. pro kg: y = 4 · x. Die Gerade ist steiler.")
        g2 = formel(r"y = 4 \cdot x", 46, color=VIOLETT).move_to(V(X, -0.4))
        lin2 = Line(ax.c2p(0, 0), ax.c2p(4, 16), color=VIOLETT, stroke_width=4)
        self.play(Write(g2), Create(lin2))
        self.pause(2.0)

        # 6
        m = Text("y = a · x\na = Wert für 1 Einheit", font_size=28).move_to(V(X, -1.9))
        self.schritt("Merke: Proportional heisst y = a · x. a ist der Wert für 1 Einheit.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
