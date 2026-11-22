from matheo_stil import *

META = {
    "id": "prisma-volumen-scheiben",
    "titel": "Volumen des Prismas – Grundfläche mal Höhe",
    "lernziele": ["M2K4-4b-1"],
    "uebungen": ["m2-4a-1", "m2-4a-fehlend"],
    "kernidee": "Ein gerades Prisma ist ein Stapel aus gleich grossen Scheiben in Form der Grundfläche. "
                "Darum ist sein Volumen Grundfläche mal Höhe – wie beim Quader.",
    "merksatz": "Volumen Prisma: V = G · h (Grundfläche mal Höhe).",
}

D = np.array([0.6, 0.4, 0])
O = V(-5.6, -2.2)
H = 2.6
DREI = [(0, 0), (3.2, 0), (1.0, 2.2)]          # Grundfläche: (x, Tiefe)


def p(x, y, z):
    return O + V(x, z) + D * y


def flaeche_auf(z, farbe=GELB, deckkraft=0.6):
    return Polygon(*[p(x, y, z) for x, y in DREI], color=TINTE, stroke_width=3, fill_color=farbe, fill_opacity=deckkraft)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel passt in ein Prisma?")
        X = 3.3
        P1, P2, P3 = [p(x, y, 0) for x, y in DREI]
        Q1, Q2, Q3 = [p(x, y, H) for x, y in DREI]
        unten = flaeche_auf(0)
        versteckt = VGroup(DashedLine(P1, P3, color=GRAU), DashedLine(P2, P3, color=GRAU), DashedLine(P3, Q3, color=GRAU))
        sichtbar = VGroup(Line(P1, P2), Line(P1, Q1), Line(P2, Q2), Polygon(Q1, Q2, Q3, color=TINTE, stroke_width=4))
        for l in sichtbar:
            l.set_stroke(width=4)
        g_lbl = formel("G", 40, color=TINTE).move_to(p(1.4, 0.7, 0))

        # 1
        self.schritt("Ein Prisma hat unten und oben die gleiche Fläche. Sie heisst Grundfläche G.")
        self.play(DrawBorderThenFill(unten), FadeIn(g_lbl))
        self.play(Create(versteckt), Create(sichtbar), run_time=1.5)
        self.pause(2.5)

        # 2 – Scheiben
        self.schritt("Stell dir dünne Scheiben vor, alle genau so gross wie G. Wir stapeln sie.")
        scheiben = VGroup()
        for k in range(1, 7):
            s = flaeche_auf(0, GELB, 0.35)
            self.add(s)
            self.play(s.animate.shift(UP * H * k / 6), run_time=0.45)
            scheiben.add(s)
        self.pause(2.0)

        # 3 – Höhe
        h_pfeil = DoubleArrow(p(3.2, 0, 0) + V(0.35, 0), p(3.2, 0, H) + V(0.35, 0), buff=0, color=ROT, stroke_width=4, tip_length=0.2)
        h_lbl = formel("h", 40, color=ROT).next_to(h_pfeil, RIGHT, buff=0.15)
        self.schritt("Der Stapel ist so hoch wie das Prisma. Diese Höhe heisst h.")
        self.play(GrowFromCenter(h_pfeil), FadeIn(h_lbl))
        self.pause(2.5)

        # 4 – Formel
        f = formel(r"V = G \cdot h", 56).move_to(V(X, 1.6))
        self.schritt("Also: Volumen = Grundfläche mal Höhe. Genau wie beim Quader.")
        self.play(TransformFromCopy(VGroup(g_lbl, h_lbl), f))
        self.pause(2.5)

        # 5 – Beispiel
        b1 = formel(r"G = 6\ \text{cm}^2,\ \ h = 5\ \text{cm}", 38).move_to(V(X, 0.2))
        b2 = formel(r"V = 6 \cdot 5 = 30\ \text{cm}^3", 44, color=ROT).move_to(V(X, -0.8))
        self.schritt("Beispiel: G = 6 cm² und h = 5 cm. Dann ist V = 6 · 5 = 30 cm³.")
        self.play(Write(b1))
        self.play(Write(b2))
        self.pause(2.5)

        # 6
        self.schritt("Das gilt für jedes gerade Prisma – egal, welche Form die Grundfläche hat.")
        self.merksatz(f)
        self.pause(3.5)
