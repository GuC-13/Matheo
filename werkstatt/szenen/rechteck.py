from matheo_stil import *

META = {
    "id": "rechteck-umfang-flaeche",
    "titel": "Rechteck: Umfang und Fläche – und andere Figuren mit gleicher Fläche",
    "lernziele": ["M1K7-7a-1", "M1K7-7a-4"],
    "uebungen": ["7a-umfang", "7a-flaeche", "3c-rect"],
    "kernidee": "Der Umfang ist der Weg rundherum: 2 · (Länge + Breite). Die Fläche zählt die Häuschen: "
                "Länge · Breite. Andere Figuren mit gleich vielen Häuschen haben dieselbe Fläche.",
    "merksatz": "Umfang u = 2 · (a + b). Fläche A = a · b.",
}

E = 0.6


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Rechteck: Umfang und Fläche")
        X = 3.2
        x0, y0 = -6.0, -0.9
        rect = Rectangle(width=5 * E, height=3 * E, color=TINTE, stroke_width=5).move_to(V(x0 + 2.5 * E, y0 + 1.5 * E))
        gitter = VGroup(*[Square(E, color="#DDD5C4", stroke_width=1.5).move_to(V(x0 + (i + 0.5) * E, y0 + (j + 0.5) * E))
                          for i in range(5) for j in range(3)])
        la = Text("a = 5 cm", font_size=24).next_to(rect, DOWN, 0.15)
        lb = Text("b = 3 cm", font_size=24).next_to(rect, LEFT, 0.15).rotate(PI / 2)

        # 1
        self.schritt("Ein Rechteck ist 5 cm lang und 3 cm breit.")
        self.play(FadeIn(gitter), Create(rect), FadeIn(la), FadeIn(lb))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Umfang = einmal ganz rundherum: 5 + 3 + 5 + 3.")
        rand = rect.copy().set_stroke(ROT, 8)
        self.play(Create(rand), run_time=2.5)
        u = formel(r"u = 2\cdot(5 + 3) = 16\text{ cm}", 42, color=ROT).move_to(V(X, 1.9))
        self.play(Write(u))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Fläche = Anzahl Häuschen. 3 Reihen mit je 5 Häuschen von 1 cm².")
        self.play(*[q.animate.set_fill(BLAU, 0.5) for q in gitter], run_time=1.5)
        a = formel(r"A = 5\cdot 3 = 15\text{ cm}^2", 42, color=BLAU).move_to(V(X, 1.1))
        self.play(Write(a))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Auch eine andere Figur kann 15 cm² haben – wenn sie 15 Häuschen hat.")
        form = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (0, 1), (1, 1), (2, 1), (3, 1),
                (0, 2), (1, 2), (0, 3), (1, 3)]
        bx, by = -1.4, -2.2
        L = VGroup(*[Square(E, color=TINTE, stroke_width=2, fill_color=GRUEN, fill_opacity=0.5)
                     .move_to(V(bx + (i + 0.5) * E, by + (j + 0.5) * E)) for i, j in form])
        self.play(LaggedStart(*[FadeIn(q) for q in L], lag_ratio=0.06))
        self.play(Write(Text("auch 15 cm²", font_size=26, color=GRUEN).move_to(V(bx + 3.2, by + 1.7))))
        self.pause(2.5)

        # 5
        m = Text("Umfang: 2 · (a + b)\nFläche: a · b", font_size=30).move_to(V(4.7, -1.1))
        self.schritt("Merke: Umfang = 2 mal (Länge plus Breite). Fläche = Länge mal Breite.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
