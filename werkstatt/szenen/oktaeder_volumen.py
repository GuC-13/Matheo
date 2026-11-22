from matheo_stil import *

META = {
    "id": "oktaeder-volumen",
    "titel": "Volumen platonischer Körper – das Oktaeder als Doppelpyramide",
    "lernziele": ["M3K5-5b-3"],
    "uebungen": ["m3-5b-faces", "m3-5d-formel"],
    "kernidee": "Ein Oktaeder besteht aus zwei quadratischen Pyramiden. Die Höhe einer Pyramide ist die halbe "
                "Diagonale des Quadrats: a : √2. Volumen = 2 · a² · h : 3. Für a = 6 cm sind das etwa 101,8 cm³.",
    "merksatz": "Oktaeder = 2 Pyramiden. V = 2 · ⅓ · a² · h.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Volumen des Oktaeders")
        X = 3.3
        K = 0.62
        o = V(-4.3, -0.4)

        def P(x, y, z):
            return o + V(K * (x + 0.5 * y), K * (z + 0.4 * y))

        a = 3
        A, B, C, D = P(-1.5, -1.5, 0), P(1.5, -1.5, 0), P(1.5, 1.5, 0), P(-1.5, 1.5, 0)
        T, U = P(0, 0, 2.12), P(0, 0, -2.12)

        # 1
        self.schritt("Ein Oktaeder hat 8 gleichseitige Dreiecke. Kantenlänge a = 6 cm.")
        oben = VGroup(*[Polygon(T, p, q, color=BLAU, fill_opacity=0.2, stroke_width=3) for p, q in [(A, B), (B, C), (C, D), (D, A)]])
        unten = VGroup(*[Polygon(U, p, q, color=ROT, fill_opacity=0.2, stroke_width=3) for p, q in [(A, B), (B, C), (C, D), (D, A)]])
        self.play(FadeIn(oben), FadeIn(unten))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Es sind zwei quadratische Pyramiden, Boden an Boden.")
        self.play(oben.animate.shift(UP * 0.4), unten.animate.shift(DOWN * 0.4))
        self.play(Create(Polygon(A, B, C, D, color=GRUEN, stroke_width=4).shift(UP * 0.4)))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Höhe einer Pyramide = halbe Diagonale des Quadrats: 6 : √2 ≈ 4,24 cm.")
        f1 = formel(r"h = \frac{a}{\sqrt{2}} \approx 4{,}24 \text{ cm}", 40, color=VIOLETT).move_to(V(X - 0.3, 1.9))
        self.play(Write(f1))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Eine Pyramide: 36 · 4,24 : 3 ≈ 50,9 cm³. Mal 2 ≈ 101,8 cm³.")
        f2 = formel(r"V = 2 \cdot \tfrac{1}{3} \cdot 6^2 \cdot 4{,}24 \approx 101{,}8 \text{ cm}^3", 38, color=GRUEN).move_to(V(X - 0.6, 0.8))
        self.play(Write(f2))
        self.pause(2.0)

        # 5
        m = Text("Oktaeder = 2 Pyramiden\nV = 2 · ⅓ · a² · h", font_size=28).move_to(V(X, -0.8))
        self.schritt("Merke: Platonische Körper in Pyramiden zerlegen. Das Oktaeder sind zwei.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
