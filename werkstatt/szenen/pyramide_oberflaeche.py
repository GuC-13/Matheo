from matheo_stil import *

META = {
    "id": "pyramide-oberflaeche-netz",
    "titel": "Oberfläche der Pyramide – Quadrat und vier Dreiecke",
    "lernziele": ["M2K4-4c-4"],
    "uebungen": ["m2-4c-ober"],
    "kernidee": "Das Netz einer quadratischen Pyramide besteht aus der Grundfläche und vier gleichen Dreiecken (Mantel). "
                "Für die Dreiecke braucht man ihre eigene Höhe, nicht die Körperhöhe.",
    "merksatz": "O = G + M, M = 4 · (a · h_s : 2)",
}

E = 0.33
GOLD = "#C2850C"
M0 = V(-3.4, 0.05)
A = 6 * E
HS = 5 * E


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Oberfläche der Pyramide")
        X = 3.5
        a = A / 2
        ecken = [M0 + V(-a, -a), M0 + V(a, -a), M0 + V(a, a), M0 + V(-a, a)]
        quad = Polygon(*ecken, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.45)
        dreiecke = VGroup()
        for i in range(4):
            p, q = ecken[i], ecken[(i + 1) % 4]
            mitte = (p + q) / 2
            aussen = (mitte - M0) / np.linalg.norm(mitte - M0)
            dreiecke.add(Polygon(p, q, mitte + aussen * HS, color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.45))
        la = formel(r"a = 6", 30).move_to(M0 + V(0, -a + 0.28))

        # 1
        self.schritt("Eine Pyramide mit einem Quadrat als Boden. Wir klappen sie auf: das Netz.")
        self.play(FadeIn(quad))
        self.play(LaggedStart(*[GrowFromEdge(d, -((d.get_center() - M0) / np.linalg.norm(d.get_center() - M0)).round())
                                for d in dreiecke], lag_ratio=0.3), run_time=2.0)
        self.pause(2.5)

        # 2
        g = formel(r"G = 6 \cdot 6 = 36", 40, color=BLAU).move_to(V(X, 2.0))
        self.schritt("Schritt 1: Der Boden ist ein Quadrat mit 6 cm Seite: 6 · 6 = 36 cm².")
        self.play(Write(la))
        self.play(Write(g))
        self.pause(2.5)

        # 3
        d0 = dreiecke[1]                      # rechtes Dreieck
        fuss, spitze = M0 + V(a, 0), M0 + V(a + HS, 0)
        hs = DashedLine(fuss, spitze, color=ROT, stroke_width=4)
        lh = formel(r"h_s = 5", 34, color=ROT).move_to(spitze + V(0.85, 0))
        d1 = formel(r"6 \cdot 5 : 2 = 15", 40, color=GRUEN).move_to(V(X, 0.9))
        self.schritt("Schritt 2: Ein Dreieck hat Grundseite 6 cm und Höhe 5 cm: 6 · 5 : 2 = 15 cm².")
        self.play(Indicate(d0, color=GRUEN))
        self.play(Create(hs), Write(lh))
        self.play(Write(d1))
        self.pause(2.5)

        # 4
        m = formel(r"M = 4 \cdot 15 = 60", 40, color=GRUEN).move_to(V(X, -0.1))
        self.schritt("Es sind 4 gleiche Dreiecke: 4 · 15 = 60 cm². Das ist der Mantel.")
        self.play(LaggedStart(*[Indicate(d, color=GRUEN) for d in dreiecke], lag_ratio=0.2))
        self.play(Write(m))
        self.pause(2.5)

        # 5
        o = formel(r"O = 36 + 60 = 96\ \text{cm}^2", 42, color=GOLD).move_to(V(X, -1.2))
        self.schritt("Schritt 3: Boden + Mantel = 36 + 60 = 96 cm². Das ist die Oberfläche.")
        self.play(Write(o))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Oberfläche = Grundfläche + 4 Dreiecke. Nimm die Höhe des Dreiecks!")
        self.merksatz(o)
        self.pause(3.5)
