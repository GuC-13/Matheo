from matheo_stil import *

META = {
    "id": "bruchteile-figur",
    "titel": "Bruchteile von Figuren – Nenner und Zähler",
    "lernziele": ["M2K1-1a-1"],
    "uebungen": ["m2-1a-von", "m2-1a-comp"],
    "kernidee": "Der Nenner sagt, in wie viele gleich grosse Teile das Ganze geteilt ist. Der Zähler sagt, wie viele "
                "Teile gefärbt sind. Die Teile müssen gleich gross sein!",
    "merksatz": "Nenner = Anzahl gleicher Teile. Zähler = Anzahl gefärbter Teile.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Bruchteile von Figuren")
        X = 3.4
        w, h = 4.8, 1.4
        x0, y0 = -3.6, 1.3
        teile = VGroup(*[Rectangle(width=w / 8, height=h, color=TINTE, stroke_width=3).move_to(V(x0 - w / 2 + (i + 0.5) * w / 8, y0))
                         for i in range(8)])

        # 1
        self.schritt("Ein Streifen ist in 8 gleich grosse Teile geteilt.")
        self.play(Create(teile))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Die Anzahl Teile kommt nach unten. Das ist der Nenner: 8.")
        b = MathTex(r"\frac{\phantom{3}}{8}", font_size=70).move_to(V(X, 1.3))
        self.play(Write(b))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: 3 Teile sind gefärbt. Diese Zahl kommt nach oben. Das ist der Zähler.")
        self.play(*[teile[i].animate.set_fill(BLAU, 0.6) for i in range(3)])
        b2 = MathTex(r"\frac{3}{8}", font_size=70, color=BLAU).move_to(V(X, 1.3))
        self.play(ReplacementTransform(b, b2))
        self.pause(2.0)

        # 4
        k = Circle(1.1, color=TINTE, stroke_width=3).move_to(V(-5.0, -1.2))
        s1 = Sector(radius=1.1, start_angle=PI / 2, angle=PI / 2, arc_center=V(-5.0, -1.2), color=GRUEN, fill_opacity=0.6, stroke_width=0)
        lin = VGroup(Line(V(-6.1, -1.2), V(-3.9, -1.2), color=TINTE, stroke_width=3), Line(V(-5.0, -2.3), V(-5.0, -0.1), color=TINTE, stroke_width=3))
        self.schritt("Schritt 3: Beim Kreis ist es genauso. 1 von 4 gleichen Teilen ist gefärbt: ein Viertel.")
        self.play(Create(k), Create(lin))
        self.play(FadeIn(s1))
        self.play(Write(MathTex(r"\frac{1}{4}", font_size=60, color=GRUEN).move_to(V(-3.1, -1.2))))
        self.pause(2.0)

        # 5
        q = Square(2.0, color=TINTE, stroke_width=3).move_to(V(-0.6, -1.2))
        falsch = Line(V(-1.6, -1.2), V(-0.1, -0.2), color=TINTE, stroke_width=3)
        self.schritt("Achtung: Die Teile müssen gleich gross sein. Sonst ist es kein halbes Quadrat!")
        self.play(Create(q), Create(falsch))
        self.play(Create(Cross(scale_factor=0.5, stroke_color=ROT, stroke_width=6).move_to(V(-0.6, -1.2))))
        self.pause(2.0)

        # 6
        m = Text("Nenner: Anzahl gleicher Teile\nZähler: Anzahl gefärbter Teile", font_size=26).move_to(V(4.0, -0.5))
        self.schritt("Merke: Der Nenner zählt die gleichen Teile, der Zähler die gefärbten Teile.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
