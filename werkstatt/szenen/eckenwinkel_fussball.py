from matheo_stil import *

META = {
    "id": "eckenwinkel-fussball",
    "titel": "Warum der Fussball rund wird – die Eckenwinkelsumme",
    "lernziele": ["M3K5-5c-1", "M3K5-5c-2"],
    "uebungen": ["m3-5c-eckenwinkel", "m3-5c-1"],
    "kernidee": "An jeder Ecke des klassischen Fussballs treffen 2 Sechsecke (je 120°) und 1 Fünfeck (108°) zusammen: "
                "348°. Weil das weniger als 360° ist, wölbt sich die Fläche – ein Körper entsteht. Je näher die Summe an "
                "360° liegt, desto runder ist der Ball. Genau 360° gibt eine flache Fläche.",
    "merksatz": "Eckenwinkelsumme unter 360° → Körper. Knapp unter 360° → fast rund.",
}


def ngon(n, r, mitte, farbe, dreh=0):
    return RegularPolygon(n, color=farbe, fill_opacity=0.35, stroke_width=3).scale(r).rotate(dreh).move_to(mitte)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Eckenwinkelsumme")
        X = 3.3

        # 1
        self.schritt("Drei Sechsecke an einer Ecke: 3 · 120° = 360°. Das liegt flach – kein Ball.")
        E = V(-4.0, 0.6)
        s = 0.8
        h1 = ngon(6, s, E + s * V(np.cos(PI / 2), np.sin(PI / 2)), BLAU, PI / 6)
        h2 = ngon(6, s, E + s * V(np.cos(PI / 2 + 2 * PI / 3), np.sin(PI / 2 + 2 * PI / 3)), BLAU, PI / 6)
        h3 = ngon(6, s, E + s * V(np.cos(PI / 2 + 4 * PI / 3), np.sin(PI / 2 + 4 * PI / 3)), BLAU, PI / 6)
        self.play(FadeIn(h1), FadeIn(h2), FadeIn(h3), FadeIn(punkt(E, ROT, 0.08)))
        f0 = formel(r"3 \cdot 120^\circ = 360^\circ", 40, color=BLAU).move_to(V(X - 0.4, 2.0))
        self.play(Write(f0))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Beim Fussball ersetzt ein Fünfeck ein Sechseck: 120° + 120° + 108° = 348°.")
        p5 = ngon(5, s * 0.9, h3.get_center(), ROT, PI / 2)
        self.play(Transform(h3, p5))
        f1 = formel(r"120^\circ + 120^\circ + 108^\circ = 348^\circ", 38, color=ROT).move_to(V(X - 0.4, 1.1))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Es fehlen 12°. Darum muss sich die Fläche nach oben wölben.")
        f2 = formel(r"360^\circ - 348^\circ = 12^\circ", 38, color=VIOLETT).move_to(V(X - 0.4, 0.2))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: 348° liegt nahe bei 360°, darum wird der Ball schön rund.")
        ball = Circle(radius=0.9, color=TINTE, stroke_width=3).move_to(V(-4.0, -1.8))
        mitte = ngon(5, 0.3, ball.get_center(), TINTE, PI / 2).set_fill(TINTE, 0.8)
        self.play(Create(ball), FadeIn(mitte))
        self.pause(2.0)

        # 5
        m = Text("unter 360° → Körper\nnahe 360° → fast rund", font_size=28).move_to(V(X, -1.3))
        self.schritt("Merke: Eckenwinkelsumme unter 360° gibt einen Körper, knapp darunter einen runden.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
