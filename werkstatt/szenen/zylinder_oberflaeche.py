from matheo_stil import *

META = {
    "id": "zylinder-mantel-oberflaeche",
    "titel": "Zylinder – Netz, Mantel und Oberfläche",
    "lernziele": ["M2K8-8-2", "M2K8-8-3"],
    "uebungen": ["m2-8-surf", "m2-8-fehlend"],
    "kernidee": "Rollt man den Mantel eines Zylinders ab, entsteht ein Rechteck: so lang wie der Kreisumfang, so hoch wie der Zylinder. "
                "Oberfläche = 2 Kreise + Mantel.",
    "merksatz": "M = 2 · r · π · h, O = 2 · G + M",
}

GOLD = "#C2850C"
E = 0.4
R, H = 2 * E, 5 * E
U = 2 * np.pi * R
X0, Y0 = -4.5, -1.0        # linke untere Ecke des Mantels


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Oberfläche des Zylinders")
        X = 4.0
        zx = -6.0
        zyl = VGroup(Ellipse(width=2 * R, height=0.3, color=TINTE, stroke_width=3).move_to(V(zx, Y0)),
                     Ellipse(width=2 * R, height=0.3, color=TINTE, stroke_width=3).move_to(V(zx, Y0 + H)),
                     Line(V(zx - R, Y0), V(zx - R, Y0 + H), stroke_width=3), Line(V(zx + R, Y0), V(zx + R, Y0 + H), stroke_width=3))
        mantel = Rectangle(width=U, height=H, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.45).move_to(V(X0 + U / 2, Y0 + H / 2))
        k1 = Circle(R, color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.5).move_to(V(X0 + U / 2, Y0 + H + R))
        k2 = Circle(R, color=TINTE, stroke_width=3, fill_color=GRUEN, fill_opacity=0.5).move_to(V(X0 + U / 2, Y0 - R))

        # 1
        self.schritt("Ein Zylinder: unten und oben ein Kreis, rundherum der Mantel.")
        self.play(Create(zyl))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Den Mantel aufschneiden und abrollen. Er wird ein Rechteck.")
        streifen = Rectangle(width=2 * R, height=H, stroke_width=0, fill_color=BLAU, fill_opacity=0.45).move_to(V(zx, Y0 + H / 2))
        self.play(FadeIn(streifen))
        self.play(Transform(streifen, mantel), run_time=2.0)
        self.play(FadeIn(k1), FadeIn(k2))
        self.pause(2.0)

        # 3
        lu = formel(r"2 \cdot r \cdot \pi", 34, color=ROT).move_to(V(X0 + U / 2, Y0 + H / 2))
        lh = formel("h", 34, color=ROT).move_to(V(X0 + U + 0.3, Y0 + H / 2))
        self.schritt("Das Rechteck ist so lang wie der Kreisumfang (2 · r · Pi) und so hoch wie der Zylinder.")
        self.play(Write(lu), Write(lh))
        self.pause(2.5)

        # 4
        m = formel(r"M = 2 \cdot 2 \cdot \pi \cdot 5 \approx 62.8", 38, color=BLAU).move_to(V(X, 1.8))
        self.schritt("Mantel = Umfang mal Höhe. Mit r = 2 cm, h = 5 cm: 2 · 2 · Pi · 5, etwa 62.8 cm².")
        self.play(Write(m))
        self.pause(2.5)

        # 5
        g = formel(r"2 \cdot G = 2 \cdot 2 \cdot 2 \cdot \pi \approx 25.1", 38, color=GRUEN).move_to(V(X, 0.8))
        o = formel(r"O \approx 62.8 + 25.1 = 87.9\ \text{cm}^2", 38, color=GOLD).move_to(V(X, -0.2))
        self.schritt("Schritt 2: Dazu die 2 Kreise: je 2 · 2 · Pi. Zusammen etwa 87.9 cm².")
        self.play(Write(g))
        self.play(Write(o))
        self.pause(3.0)

        # 6
        f = formel(r"O = 2 \cdot G + M", 48).move_to(V(X, -1.4))
        self.schritt("Merke: Oberfläche = 2 Kreise + Mantel. Mantel = Umfang mal Höhe.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
