from matheo_stil import *

META = {
    "id": "figur-mit-halbkreis",
    "titel": "Figuren mit Halbkreis – Fläche und Umfang",
    "lernziele": ["M2K6-6a-4"],
    "uebungen": ["m2-6a-zusammen"],
    "kernidee": "Zusammengesetzte Figuren in bekannte Teile zerlegen (Quadrat, Halbkreis). Fläche: Teilflächen addieren. "
                "Umfang: nur den äusseren Rand zusammenzählen – innere Linien zählen nicht.",
    "merksatz": "Fläche: Teile addieren. Umfang: nur den Rand aussen herum.",
}

GOLD = "#C2850C"
E = 0.75          # 1 cm
X0, Y0 = -5.6, -2.2
A = 4 * E


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ein Fenster mit Halbkreis")
        X = 3.2
        q = Polygon(V(X0, Y0), V(X0 + A, Y0), V(X0 + A, Y0 + A), V(X0, Y0 + A), stroke_width=0, fill_color=BLAU, fill_opacity=0.45)
        hk = Sector(radius=A / 2, start_angle=0, angle=PI, arc_center=V(X0 + A / 2, Y0 + A), stroke_width=0, fill_color=GRUEN, fill_opacity=0.5)
        rand = VGroup(Line(V(X0, Y0 + A), V(X0, Y0)), Line(V(X0, Y0), V(X0 + A, Y0)), Line(V(X0 + A, Y0), V(X0 + A, Y0 + A)),
                      Arc(A / 2, 0, PI, arc_center=V(X0 + A / 2, Y0 + A))).set_stroke(TINTE, 5)
        innen = DashedLine(V(X0, Y0 + A), V(X0 + A, Y0 + A), color=GRAU)
        la = formel(r"4\ \text{cm}", 32).move_to(V(X0 + A / 2, Y0 - 0.3))

        # 1
        self.schritt("Ein Fenster: unten ein Quadrat mit 4 cm Seite, oben ein Halbkreis.")
        self.play(FadeIn(q), FadeIn(hk), Create(rand), Write(la))
        self.pause(2.5)

        # 2
        g1 = formel(r"\text{Quadrat: } 4 \cdot 4 = 16", 38, color=BLAU).move_to(V(X, 2.1))
        self.schritt("Schritt 1: In bekannte Teile zerlegen. Das Quadrat hat 4 · 4 = 16 cm².")
        self.play(Create(innen))
        self.play(hk.animate.shift(UP * 0.3))
        self.play(Write(g1))
        self.pause(2.5)

        # 3
        rr = Line(V(X0 + A / 2, Y0 + A + 0.3), V(X0 + A, Y0 + A + 0.3), color=ROT, stroke_width=4)
        lr = formel(r"r = 2", 30, color=ROT).move_to(V(X0 + A + 0.55, Y0 + A + 0.3))
        g2 = formel(r"\text{Halbkreis: } 2 \cdot 2 \cdot \pi : 2 \approx 6.28", 38, color=GRUEN).move_to(V(X, 1.3))
        self.schritt("Halbkreis mit Radius 2 cm: 2 · 2 · Pi : 2, also etwa 6.28 cm².")
        self.play(Create(rr), Write(lr))
        self.play(Write(g2))
        self.pause(2.5)

        # 4
        g3 = formel(r"A = 16 + 6.28 = 22.28\ \text{cm}^2", 40, color=GOLD).move_to(V(X, 0.4))
        self.schritt("Fläche zusammen: 16 + 6.28 = 22.28 cm².")
        self.play(hk.animate.shift(DOWN * 0.3), FadeOut(rr), FadeOut(lr))
        self.play(Write(g3))
        self.pause(2.5)

        # 5
        u1 = formel(r"3 \cdot 4 = 12", 38).move_to(V(X, -0.7))
        u2 = formel(r"\text{Bogen: } 2 \cdot 2 \cdot \pi : 2 \approx 6.28", 38).move_to(V(X, -1.4))
        u3 = formel(r"u = 12 + 6.28 = 18.28\ \text{cm}", 40, color=ROT).move_to(V(X, -2.2))
        self.schritt("Umfang: nur aussen herum! 3 Quadratseiten (12 cm) und der halbe Kreisbogen (6.28 cm).")
        self.play(rand.animate.set_color(ROT))
        self.play(Write(u1), Write(u2))
        self.play(Write(u3))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Fläche – Teile zusammenzählen. Umfang – nur der Rand aussen herum.")
        self.merksatz(VGroup(g3, u3))
        self.pause(3.5)
