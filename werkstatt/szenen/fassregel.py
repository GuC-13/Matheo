from matheo_stil import *

META = {
    "id": "zusammengesetzte-koerper-fassregel",
    "titel": "Zusammengesetzte Körper und die keplersche Fassregel",
    "lernziele": ["M3K5-5a-4", "M3K5-5d-4"],
    "uebungen": ["m3-5d-formel", "m3-5a-kegel"],
    "kernidee": "Zusammengesetzte Körper zerlegt man in bekannte Teile und addiert die Volumen. Für bauchige Körper wie "
                "Fässer hilft die keplersche Fassregel: V ≈ h : 6 · (G + 4 · M + D), mit Boden G, Mittelfläche M und Deckel D.",
    "merksatz": "Zerlegen und addieren. Fass: V ≈ h/6 · (G + 4M + D).",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zusammengesetzte Körper")
        X = 3.3

        # 1
        self.schritt("Ein Silo: unten ein Zylinder (r = 2 m, h = 5 m), oben ein Kegel (h = 3 m).")
        zyl = Rectangle(width=2.0, height=2.5, color=BLAU, fill_opacity=0.3, stroke_width=3).move_to(V(-4.8, -0.9))
        boden = Ellipse(width=2.0, height=0.4, color=BLAU, stroke_width=3).move_to(zyl.get_bottom())
        keg = Polygon(zyl.get_corner(UL), zyl.get_top() + UP * 1.5, zyl.get_corner(UR), color=ROT, fill_opacity=0.3, stroke_width=3)
        self.play(FadeIn(zyl), FadeIn(boden), FadeIn(keg))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Zerlegen und jedes Teil einzeln berechnen.")
        f1 = formel(r"V_Z = \pi \cdot 2^2 \cdot 5 = 20\pi", 38, color=BLAU).move_to(V(-0.6, 1.9))
        f2 = formel(r"V_K = \pi \cdot 2^2 \cdot 3 : 3 = 4\pi", 38, color=ROT).move_to(V(-0.6, 1.1))
        self.play(Write(f1))
        self.play(Write(f2))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Addieren: 24 mal Pi, etwa 75,4 m³.")
        f3 = formel(r"V = 24\pi \approx 75{,}4 \text{ m}^3", 42, color=GRUEN).move_to(V(-0.6, 0.2))
        self.play(Write(f3))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Ein Fass ist bauchig. Kepler: V ≈ h : 6 · (Boden + 4 · Mitte + Deckel).")
        fass = VGroup(ArcBetweenPoints(V(0.4, -2.4), V(0.4, -0.4), angle=-0.6, color=VIOLETT, stroke_width=3),
                      ArcBetweenPoints(V(1.8, -2.4), V(1.8, -0.4), angle=0.6, color=VIOLETT, stroke_width=3),
                      Ellipse(width=1.4, height=0.3, color=VIOLETT).move_to(V(1.1, -0.4)),
                      Ellipse(width=1.4, height=0.3, color=VIOLETT).move_to(V(1.1, -2.4)),
                      DashedLine(V(0.25, -1.4), V(1.95, -1.4), color=VIOLETT))
        self.play(Create(fass))
        f4 = formel(r"V \approx \tfrac{h}{6}(G + 4M + D)", 40, color=VIOLETT).move_to(V(X + 1.0, 1.9))
        self.play(Write(f4))
        self.pause(2.0)

        # 5
        self.schritt("Beispiel: h = 9 dm, G = D = 12 dm², M = 16 dm². V ≈ 1,5 · 88 = 132 Liter.")
        f5 = formel(r"\tfrac{9}{6}(12 + 64 + 12) = 132 \text{ dm}^3", 36, color=VIOLETT).move_to(V(X + 1.0, 1.0))
        self.play(Write(f5))
        self.pause(2.0)

        # 6
        m = Text("zerlegen → addieren\nFass: Keplers Regel", font_size=26).move_to(V(4.4, -1.4))
        self.schritt("Merke: Zusammengesetzte Körper zerlegen und addieren. Für Fässer: Fassregel.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
