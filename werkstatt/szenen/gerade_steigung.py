from matheo_stil import *

META = {
    "id": "gerade-steigung-achsenabschnitt",
    "titel": "Die Gerade y = a·x + b zeichnen",
    "lernziele": ["M3K1-1a-2", "M3K1-1a-3"],
    "uebungen": ["m3-1a-graph-m", "m3-1a-graph-q", "m3-1a-gleichung"],
    "kernidee": "b sagt, wo die Gerade die y-Achse schneidet (Startpunkt). a ist die Steigung: "
                "1 nach rechts, a nach oben. So entsteht die Gerade Treppe für Treppe.",
    "merksatz": "y = a · x + b: Bei b auf der y-Achse starten, dann 1 nach rechts und a nach oben.",
}

E = 0.62
O = V(-5.0, -2.2)
P = lambda x, y: O + V(x * E, y * E)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Eine Gerade zeichnen")
        X = 3.3
        gitter = VGroup(*[Line(P(i, -0.5), P(i, 7.5), color="#E6DFD0", stroke_width=1.5) for i in range(0, 6)],
                        *[Line(P(-0.5, j), P(5.5, j), color="#E6DFD0", stroke_width=1.5) for j in range(0, 8)])
        ax = VGroup(Arrow(P(-0.6, 0), P(5.8, 0), buff=0, stroke_width=3, tip_length=0.2, color=TINTE),
                    Arrow(P(0, -0.6), P(0, 7.8), buff=0, stroke_width=3, tip_length=0.2, color=TINTE))
        zahlen = VGroup(*[formel(str(i), 24).move_to(P(i, 0) + V(0, -0.3)) for i in range(1, 6)],
                        *[formel(str(j), 24).move_to(P(0, j) + V(-0.3, 0)) for j in range(1, 8)])
        namen = VGroup(formel("x", 30).move_to(P(5.8, 0) + V(0, -0.35)), formel("y", 30).move_to(P(0, 7.8) + V(-0.35, 0)))
        gl = MathTex("y = ", "2", "x", "+", "1", font_size=60).move_to(V(X, 2.0))
        gl[1].set_color(ROT); gl[4].set_color(BLAU)

        # 1
        self.schritt("Eine Gerade hat eine Gleichung, zum Beispiel y = 2x + 1. Was sagen 2 und 1?")
        self.play(Create(gitter), GrowArrow(ax[0]), GrowArrow(ax[1]), FadeIn(zahlen), FadeIn(namen), run_time=1.4)
        self.play(Write(gl))
        self.pause(2.5)

        # 2 – b
        start = Dot(P(0, 1), radius=0.11, color=BLAU)
        bt = Text("Start auf der y-Achse", font_size=24, color=BLAU).move_to(V(X, 1.0))
        self.schritt("Die Zahl ohne x (hier 1) ist der Start: Dort schneidet die Gerade die y-Achse.")
        self.play(Indicate(gl[4], color=BLAU, scale_factor=1.5))
        self.play(TransformFromCopy(gl[4], start), FadeIn(bt))
        self.pause(2.5)

        # 3 – a
        at = Text("1 nach rechts, 2 nach oben", font_size=24, color=ROT).move_to(V(X, 0.45))

        def treppe(x0, y0):
            r = Line(P(x0, y0), P(x0 + 1, y0), color=ROT, stroke_width=5)
            o = Line(P(x0 + 1, y0), P(x0 + 1, y0 + 2), color=ROT, stroke_width=5)
            return r, o, Dot(P(x0 + 1, y0 + 2), radius=0.09, color=TINTE)

        self.schritt("Die Zahl vor dem x (hier 2) ist die Steigung: 1 nach rechts, dann 2 nach oben.")
        self.play(Indicate(gl[1], color=ROT, scale_factor=1.5), FadeIn(at))
        r, o, d = treppe(0, 1)
        self.play(Create(r)); self.play(Create(o)); self.play(FadeIn(d))
        self.pause(2.0)

        # 4 – nochmal
        self.schritt("Und noch einmal: 1 nach rechts, 2 nach oben. So geht es Treppe für Treppe.")
        r2, o2, d2 = treppe(1, 3)
        self.play(Create(r2)); self.play(Create(o2)); self.play(FadeIn(d2))
        r3, o3, d3 = treppe(2, 5)
        self.play(Create(r3), Create(o3), FadeIn(d3))
        self.pause(2.0)

        # 5 – verbinden
        gerade = Line(P(-0.3, 0.4), P(3.3, 7.6), color=VIOLETT, stroke_width=5)
        self.schritt("Alle Punkte liegen auf einer Linie. Verbinden – das ist die Gerade y = 2x + 1.")
        self.play(Create(gerade), run_time=1.5)
        self.pause(2.0)

        # 6 – Probe
        pr = formel(r"x = 2:\ \ y = 2 \cdot 2 + 1 = 5", 38, color=GRUEN).move_to(V(X, -0.7))
        self.schritt("Probe: Für x = 2 rechnen wir y = 2 · 2 + 1 = 5. Der Punkt (2 | 5) liegt darauf.")
        self.play(Write(pr))
        self.play(Indicate(d2, color=GRUEN, scale_factor=2.5))
        self.pause(2.5)

        # 7
        allg = MathTex("y = ", "a", r" \cdot x + ", "b", font_size=50).move_to(V(X, -1.8))
        allg[1].set_color(ROT); allg[3].set_color(BLAU)
        self.schritt("Merke: Bei der Zahl ohne x starten. Dann 1 nach rechts und «Zahl vor x» nach oben.")
        self.play(Write(allg))
        self.merksatz(VGroup(gl, at))
        self.pause(3.5)
