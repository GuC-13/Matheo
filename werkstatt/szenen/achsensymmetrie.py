from matheo_stil import *

META = {
    "id": "achsensymmetrie",
    "titel": "Achsensymmetrie – falten, bis beide Hälften passen",
    "lernziele": ["M1K1-1a-1", "M1K1-1a-2"],
    "uebungen": ["1a-symachse", "1a-symachse-mehrere", "1a-1"],
    "kernidee": "Eine Symmetrieachse ist eine Faltlinie: Faltet man die Figur dort, liegen beide Hälften genau "
                "aufeinander. Grundfiguren haben unterschiedlich viele Achsen.",
    "merksatz": "Symmetrieachse = Faltlinie. Beide Hälften decken sich genau.",
}

XS = [-5.0, -1.7, 1.7, 5.0]
YM = 0.9


def achse(p, q, farbe=ROT):
    return DashedLine(p, q, color=farbe, stroke_width=4, dash_length=0.12)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Symmetrieachsen finden")
        x = XS[0]
        links = Polygon(V(x, YM + 1.3), V(x - 1.0, YM - 1.1), V(x, YM - 1.1),
                        color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.5)
        rechts = Polygon(V(x, YM + 1.3), V(x + 1.0, YM - 1.1), V(x, YM - 1.1),
                         color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.5)

        # 1
        self.schritt("Achsensymmetrisch: Man kann die Figur so falten, dass beide Hälften aufeinander liegen.")
        self.play(FadeIn(links), FadeIn(rechts))
        a1 = achse(V(x, YM + 1.6), V(x, YM - 1.4))
        self.play(Create(a1))
        self.pause(1.0)
        self.play(Rotate(rechts, PI, axis=UP, about_point=V(x, YM)), run_time=1.6)
        self.pause(0.6)
        self.play(Rotate(rechts, PI, axis=UP, about_point=V(x, YM)), run_time=1.2)
        t1 = Text("1 Achse", font_size=28).move_to(V(x, -0.75))
        self.play(FadeIn(t1))
        self.pause(2.0)

        # 2
        x = XS[1]
        r = Rectangle(width=2.4, height=1.5, color=TINTE, stroke_width=4, fill_color=GRUEN, fill_opacity=0.45).move_to(V(x, YM))
        self.schritt("Schritt 1: Rechteck. Senkrecht und waagrecht in der Mitte falten geht. Die Diagonale passt nicht!")
        self.play(FadeIn(r))
        self.play(Create(achse(V(x, YM + 1.1), V(x, YM - 1.1))), Create(achse(V(x - 1.5, YM), V(x + 1.5, YM))))
        dg = DashedLine(V(x - 1.2, YM - 0.75), V(x + 1.2, YM + 0.75), color=GRAU, stroke_width=3)
        kreuz = Cross(scale_factor=0.18, stroke_color=ROT, stroke_width=5).move_to(V(x + 0.75, YM + 0.75 * 0.62 + 0.05))
        self.play(Create(dg))
        self.play(Create(kreuz))
        t2 = Text("2 Achsen", font_size=28).move_to(V(x, -0.75))
        self.play(FadeIn(t2))
        self.pause(2.5)

        # 3
        x = XS[2]
        q = Square(1.9, color=TINTE, stroke_width=4, fill_color=GELB, fill_opacity=0.45).move_to(V(x, YM))
        self.schritt("Schritt 2: Quadrat. Hier passen auch die Diagonalen: 4 Achsen.")
        self.play(FadeIn(q))
        h = 1.25
        self.play(*[Create(achse(V(x, YM) + h * v, V(x, YM) - h * v))
                    for v in (V(0, 1), V(1, 0), V(0.75, 0.75), V(-0.75, 0.75))])
        t3 = Text("4 Achsen", font_size=28).move_to(V(x, -0.75))
        self.play(FadeIn(t3))
        self.pause(2.5)

        # 4
        x = XS[3]
        M = V(x, YM - 0.2)
        ecken = [M + 1.2 * V(np.cos(a), np.sin(a)) for a in (PI / 2, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3)]
        d = Polygon(*ecken, color=TINTE, stroke_width=4, fill_color=VIOLETT, fill_opacity=0.4)
        self.schritt("Schritt 3: Gleichseitiges Dreieck. Von jeder Ecke zur Mitte der Gegenseite: 3 Achsen.")
        self.play(FadeIn(d))
        self.play(*[Create(achse(e + (e - M) * 0.15, M - (e - M) * 0.62)) for e in ecken])
        t4 = Text("3 Achsen", font_size=28).move_to(V(x, -0.75))
        self.play(FadeIn(t4))
        self.pause(2.5)

        # 5
        m = Text("Symmetrieachse = Faltlinie:\nbeide Hälften decken sich genau.", font_size=30).move_to(V(0, -2.0))
        self.schritt("Merke: Eine Symmetrieachse ist eine Faltlinie. Beide Hälften decken sich genau.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
