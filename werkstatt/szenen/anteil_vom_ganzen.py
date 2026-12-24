from matheo_stil import *

META = {
    "id": "anteil-vom-ganzen",
    "titel": "Drei Fünftel von 40 – Anteile vom Ganzen berechnen",
    "lernziele": ["M2K1-1b-3"],
    "uebungen": ["m2-1a-von", "3b-bruchteil"],
    "kernidee": "3/5 von 40: Zuerst das Ganze durch den Nenner teilen (ein Fünftel = 8), dann mal den Zähler "
                "(drei Fünftel = 24). «von» heisst mal: 3/5 · 40.",
    "merksatz": "Bruchteil von: durch den Nenner, mal den Zähler.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Anteile vom Ganzen")
        X = 3.2
        w = 8.0
        x0, y0 = -0.6, 1.4
        balken = Rectangle(width=w, height=0.9, color=TINTE, stroke_width=4).move_to(V(x0 + 0.6, y0))
        g = Text("40 Bonbons", font_size=28).next_to(balken, UP, 0.2)

        # 1
        self.schritt("Eine Tüte hat 40 Bonbons. Drei Fünftel davon sind rot. Wie viele sind das?")
        self.play(Create(balken), FadeIn(g))
        self.pause(2.0)

        # 2
        teile = VGroup(*[Rectangle(width=w / 5, height=0.9, color=TINTE, stroke_width=3).move_to(
            V(x0 + 0.6 - w / 2 + (i + 0.5) * w / 5, y0)) for i in range(5)])
        self.schritt("Schritt 1: Das Ganze in 5 gleiche Teile teilen. Ein Fünftel ist 40 : 5 = 8.")
        self.play(Create(teile))
        acht = VGroup(*[Text("8", font_size=30).move_to(t) for t in teile])
        self.play(FadeIn(acht))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Drei solche Teile nehmen: 3 · 8 = 24.")
        self.play(*[teile[i].animate.set_fill(ROT, 0.55) for i in range(3)])
        b = Brace(VGroup(teile[0], teile[2]), DOWN, color=ROT)
        self.play(GrowFromCenter(b), Write(Text("24", font_size=34, color=ROT).next_to(b, DOWN, 0.1)))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Kurz geschrieben: «von» heisst mal.")
        f = MathTex(r"\frac{3}{5} \cdot 40 = 40 : 5 \cdot 3 = 24", font_size=50, color=BLAU).move_to(V(0, -0.8))
        self.play(Write(f), run_time=2.0)
        self.pause(2.5)

        # 5
        m = Text("Bruchteil von: durch den Nenner,\nmal den Zähler", font_size=28).move_to(V(0, -2.3))
        self.schritt("Merke: Für einen Bruchteil durch den Nenner teilen und mit dem Zähler malnehmen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
