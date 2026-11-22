from matheo_stil import *

META = {
    "id": "pyramide-netz",
    "titel": "Das Netz einer Pyramide und der Höhenfusspunkt",
    "lernziele": ["M2K4-4c-2"],
    "uebungen": ["m2-4c-1", "m2-4c-ober"],
    "kernidee": "Das Netz einer quadratischen Pyramide ist ein Quadrat mit vier gleichschenkligen Dreiecken. "
                "Faltet man sie hoch, treffen sich die Spitzen genau über der Mitte des Quadrats – dem Höhenfusspunkt.",
    "merksatz": "Höhenfusspunkt = Mitte der Grundfläche (Diagonalen-Schnittpunkt).",
}

M = V(-3.0, -0.2)
A = 1.0
HS = 1.5


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Das Netz einer Pyramide")
        X = 3.6
        q = Square(2 * A, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.45).move_to(M)
        ecken = [M + V(-A, -A), M + V(A, -A), M + V(A, A), M + V(-A, A)]
        dreiecke = VGroup()
        for i in range(4):
            p, r = ecken[i], ecken[(i + 1) % 4]
            mitte = (p + r) / 2
            aus = (mitte - M) / np.linalg.norm(mitte - M)
            dreiecke.add(Polygon(p, r, mitte + HS * aus, color=TINTE, stroke_width=3, fill_color=ROT, fill_opacity=0.4))

        # 1
        self.schritt("Eine Pyramide mit quadratischer Grundfläche. Wir zeichnen zuerst das Quadrat.")
        self.play(FadeIn(q))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: An jede Seite kommt ein gleichschenkliges Dreieck. Das sind die Seitenflächen.")
        self.play(LaggedStart(*[FadeIn(d) for d in dreiecke], lag_ratio=0.3))
        self.play(FadeIn(Text("4 Dreiecke + 1 Quadrat", font_size=28).move_to(V(X, 2.0))))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Wo steht die Spitze nach dem Falten? Wir zeichnen die Diagonalen des Quadrats.")
        d1 = DashedLine(ecken[0], ecken[2], color=TINTE, stroke_width=3)
        d2 = DashedLine(ecken[1], ecken[3], color=TINTE, stroke_width=3)
        self.play(Create(d1), Create(d2))
        self.play(FadeIn(punkt(M, GRUEN, 0.12)), Write(Text("F", font_size=28, color=GRUEN).move_to(M + V(0.2, 0.45))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Beim Hochfalten treffen sich alle Spitzen genau über F. F ist der Höhenfusspunkt.")
        spitzen = [d.get_vertices()[2] for d in dreiecke]
        pf = VGroup(*[Arrow(s, M + (s - M) * 0.25, buff=0.1, color=GRUEN, stroke_width=4, tip_length=0.18) for s in spitzen])
        self.play(LaggedStart(*[GrowArrow(p) for p in pf], lag_ratio=0.2))
        self.pause(2.0)

        # 5
        m = Text("Höhenfusspunkt F =\nMitte der Grundfläche\n(Diagonalen-Schnittpunkt)", font_size=28).move_to(V(X, 0.0))
        self.schritt("Merke: Der Höhenfusspunkt liegt in der Mitte der Grundfläche, wo sich die Diagonalen schneiden.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
