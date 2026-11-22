from matheo_stil import *

META = {
    "id": "flaeche-zerlegen-ergaenzen",
    "titel": "Zusammengesetzte Figuren – zerlegen oder ergänzen",
    "lernziele": ["M1K7-7a-2", "M1K7-7a-3"],
    "uebungen": ["7a-zusammen", "7a-flaeche"],
    "kernidee": "Eine zusammengesetzte Figur in Rechtecke zerlegen und die Flächen addieren – "
                "oder zu einem grossen Rechteck ergänzen und das zu viele Stück abziehen. Beide Wege geben dasselbe.",
    "merksatz": "Zerlegen: Teilflächen zusammenzählen. Ergänzen: grosses Rechteck minus Ergänzung.",
}

E = 0.6                       # 1 cm
X0, Y0 = -5.8, -1.6
GOLD = "#C2850C"


def p(x, y):
    return V(X0 + x * E, Y0 + y * E)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie gross ist diese Fläche?")
        X = 3.3
        gitter = raster(-6.4, -2.2, -1.0, 2.0, E)
        L = Polygon(p(0, 0), p(6, 0), p(6, 2), p(3, 2), p(3, 4), p(0, 4), color=TINTE, stroke_width=5,
                    fill_color=GRAU, fill_opacity=0.25)
        masse = VGroup(formel(r"6\ \text{cm}", 30).move_to(p(3, 0) + V(0, -0.3)),
                       formel(r"4\ \text{cm}", 30).move_to(p(0, 2) + V(-0.55, 0)),
                       formel(r"3\ \text{cm}", 30).move_to(p(1.5, 4) + V(0, 0.3)),
                       formel(r"2\ \text{cm}", 30).move_to(p(6, 1) + V(0.55, 0)))

        # 1
        self.schritt("Diese Figur ist kein Rechteck. Wie gross ist ihre Fläche?")
        self.play(FadeIn(gitter))
        self.play(Create(L), Write(masse))
        self.pause(2.5)

        # 2 – zerlegen
        unten = Polygon(p(0, 0), p(6, 0), p(6, 2), p(0, 2), color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.5)
        oben = Polygon(p(0, 2), p(3, 2), p(3, 4), p(0, 4), color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.5)
        self.schritt("Weg 1 – Zerlegen: Wir schneiden die Figur in zwei Rechtecke.")
        self.play(FadeIn(unten), FadeIn(oben))
        self.play(oben.animate.shift(UP * 0.25), run_time=0.8)
        self.play(oben.animate.shift(DOWN * 0.25), run_time=0.6)
        self.pause(1.5)

        # 3
        z1 = formel(r"6 \cdot 2 = 12", 40, color=BLAU).move_to(V(X, 2.1))
        z2 = formel(r"3 \cdot 2 = 6", 40, color=GRUEN).move_to(V(X, 1.3))
        z3 = formel(r"12 + 6 = 18\ \text{cm}^2", 42, color=GOLD).move_to(V(X, 0.5))
        self.schritt("Beide Rechtecke ausrechnen und zusammenzählen: 12 + 6 = 18 cm².")
        self.play(Write(z1))
        self.play(Write(z2))
        self.play(Write(z3))
        self.pause(2.5)

        # 4 – ergänzen
        self.schritt("Weg 2 – Ergänzen: Wir machen aus der Figur ein grosses Rechteck.")
        self.play(FadeOut(unten), FadeOut(oben))
        dazu = Polygon(p(3, 2), p(6, 2), p(6, 4), p(3, 4), stroke_width=0, fill_color=ROT, fill_opacity=0.3)
        rand = VGroup(DashedLine(p(3, 4), p(6, 4), color=ROT, stroke_width=4), DashedLine(p(6, 4), p(6, 2), color=ROT, stroke_width=4))
        self.play(FadeIn(dazu), Create(rand))
        self.pause(2.0)

        # 5
        e1 = formel(r"6 \cdot 4 = 24", 40).move_to(V(X, -0.5))
        e2 = formel(r"24 - 6 = 18\ \text{cm}^2", 42, color=GOLD).move_to(V(X, -1.3))
        self.schritt("Grosses Rechteck 6 · 4 = 24. Das rote Stück ist zu viel: 24 − 6 = 18 cm².")
        self.play(Write(e1))
        self.play(Write(e2))
        self.play(FadeOut(dazu), FadeOut(rand))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Zerlegen und zusammenzählen – oder ergänzen und abziehen. Beides gibt 18 cm².")
        self.merksatz(VGroup(z3, e2))
        self.pause(3.5)
