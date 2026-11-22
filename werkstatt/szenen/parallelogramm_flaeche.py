from matheo_stil import *

META = {
    "id": "parallelogramm-flaeche",
    "titel": "Fläche des Parallelogramms – Grundseite mal Höhe",
    "lernziele": ["M1K7-7b-2"],
    "uebungen": [],
    "kernidee": "Schneidet man beim Parallelogramm ein Dreieck ab und setzt es auf der anderen Seite an, "
                "entsteht ein Rechteck mit gleicher Grundseite und gleicher Höhe.",
    "merksatz": "A = g · h (Grundseite mal Höhe, die Höhe steht senkrecht auf g)",
}

E = 0.8          # 1 cm
A, B = V(-5.8, -1.5), V(-5.8 + 5 * E, -1.5)
D = A + V(1.5 * E, 3 * E)
C = B + V(1.5 * E, 3 * E)
F = V(D[0], A[1])          # Höhenfusspunkt
GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie gross ist das Parallelogramm?")
        X = 3.5
        pg = Polygon(A, B, C, D, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.4)
        lg = formel(r"g = 5\ \text{cm}", 34).move_to((A + B) / 2 + V(0, -0.38))

        # 1
        self.schritt("Ein Parallelogramm: Die Grundseite g ist 5 cm lang. Es ist schief.")
        self.play(FadeIn(pg), Write(lg))
        self.pause(2.5)

        # 2
        hl = DashedLine(D, F, color=ROT, stroke_width=4)
        lh = formel(r"h = 3\ \text{cm}", 34, color=ROT).move_to((D + F) / 2 + V(0.9, 0.25))
        self.schritt("Schritt 1: Die Höhe h einzeichnen. Sie steht senkrecht auf der Grundseite: 3 cm.")
        self.play(Create(hl))
        self.play(Create(rechter_winkel(F, B, D, 0.25)), Write(lh))
        self.pause(2.5)

        # 3
        dreieck = Polygon(A, F, D, color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.6)
        rest = Polygon(F, B, C, D, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.4)
        self.schritt("Schritt 2: Das Dreieck links abschneiden und nach rechts schieben.")
        self.add(rest, dreieck)
        self.remove(pg)
        self.add(hl, lh)
        self.play(dreieck.animate.shift(B - A), run_time=2.0)
        self.pause(1.5)

        # 4
        self.schritt("Jetzt ist es ein Rechteck – gleich gross wie vorher, mit gleichem g und h.")
        rr = Polygon(F, F + (B - A), C, D, color=ROT, stroke_width=5)
        self.play(Create(rr))
        self.pause(2.5)

        # 5
        f1 = formel(r"\text{Fläche} = g \cdot h", 44).move_to(V(X, 1.6))
        f2 = formel(r"5 \cdot 3 = 15\ \text{cm}^2", 44, color=GOLD).move_to(V(X, 0.5))
        self.schritt("Fläche = Grundseite mal Höhe: 5 · 3 = 15 cm².")
        self.play(Write(f1))
        self.play(Write(f2))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Beim Parallelogramm rechnest du g · h – mit der senkrechten Höhe, nicht der schiefen Seite.")
        self.merksatz(f1)
        self.pause(3.5)
