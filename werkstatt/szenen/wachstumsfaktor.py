from matheo_stil import *

META = {
    "id": "wachstumsfaktor",
    "titel": "Wachstumsfaktor und Zuwachs in Prozent",
    "lernziele": ["M3K1-1b-2", "M3K1-1b-3"],
    "uebungen": ["m3-1b-prozent", "m3-1b-wachstum", "m3-1b-tabelle"],
    "kernidee": "Wächst etwas um p %, multipliziert man jedes Jahr mit dem Wachstumsfaktor 1 + p/100. 20 % Zuwachs "
                "heisst mal 1,2. Umgekehrt: Faktor 1,05 bedeutet 5 % Zuwachs, Faktor 0,9 bedeutet 10 % Abnahme.",
    "merksatz": "p % Zuwachs → Faktor 1 + p/100. Faktor 1,2 → 20 % Zuwachs.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Wachstumsfaktor")
        X = 3.3
        W = [1000, 1200, 1440, 1728]

        # 1
        self.schritt("Eine Stadt hat 1000 Kaninchen. Ihre Zahl wächst jedes Jahr um 20 %.")
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: 100 % + 20 % = 120 %. Der Wachstumsfaktor ist also 1,2.")
        f = formel(r"100\,\% + 20\,\% = 120\,\% = 1{,}2", 46, color=BLAU).move_to(V(-2.4, 2.0))
        self.play(Write(f))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Jedes Jahr mal 1,2: 1000, 1200, 1440, 1728 …")
        z = VGroup(*[formel(str(w).replace("000", "\\,000") if w == 1000 else str(w), 40).move_to(V(-5.3 + 2.0 * i, 0.7)) for i, w in enumerate(W)])
        bs = VGroup(*[sprung(z[i].get_top() + UP * 0.1, z[i + 1].get_top() + UP * 0.1, 0.4, GRUEN) for i in range(3)])
        ts = VGroup(*[formel(r"\cdot 1{,}2", 24, color=GRUEN).next_to(bs[i], UP, 0.02) for i in range(3)])
        self.play(FadeIn(z[0]))
        for i in range(3):
            self.play(Create(bs[i]), FadeIn(ts[i]), FadeIn(z[i + 1]))
        self.pause(1.5)

        # 4
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 1800, 600], x_length=3.4, y_length=2.4, tips=False,
                  axis_config={"color": TINTE, "stroke_width": 2, "include_ticks": False}).move_to(V(-3.4, -1.4))
        bal = VGroup(*[Rectangle(width=0.5, height=ax.c2p(0, w)[1] - ax.c2p(0, 0)[1], stroke_width=0,
                                 fill_color=BLAU, fill_opacity=0.6).move_to(ax.c2p(i + 0.5, 0), aligned_edge=DOWN) for i, w in enumerate(W)])
        self.schritt("Schritt 3: In der Grafik wird jeder Balken um ein Fünftel grösser.")
        self.play(Create(ax), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bal], lag_ratio=0.25))
        self.pause(1.5)

        # 5
        self.schritt("Umgekehrt: Faktor 1,05 heisst 5 % Zuwachs. Faktor 0,9 heisst 10 % Abnahme.")
        g1 = formel(r"1{,}05 \;\rightarrow\; +5\,\%", 40, color=GRUEN).move_to(V(X, 0.6 - 0.4))
        g2 = formel(r"0{,}9 \;\rightarrow\; -10\,\%", 40, color=ROT).move_to(V(X, -0.5))
        self.play(Write(g1))
        self.play(Write(g2))
        self.pause(2.0)

        # 6
        m = Text("+p %  →  Faktor 1 + p/100", font_size=28).move_to(V(X, -1.8))
        self.schritt("Merke: p % Zuwachs gibt den Faktor 1 + p/100.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
