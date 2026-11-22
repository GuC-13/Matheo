from matheo_stil import *

META = {
    "id": "pythagoras-raumdiagonale",
    "titel": "Raumdiagonale im Quader – zweimal Pythagoras",
    "lernziele": ["M2K2-2d-1"],
    "uebungen": ["m2-2d-raum"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Die Flächendiagonale e der Grundfläche und die Höhe h stehen senkrecht aufeinander. "
                "Sie bilden mit der Raumdiagonale d ein zweites rechtwinkliges Dreieck.",
    "merksatz": "Quader: d = √(l² + b² + h²). Würfel: d = a · √3.",
}

O = V(-6.2, -2.1)
L, H = 4.2, 2.6
T = V(1.3, 0.95)                 # Tiefenvektor für die Breite b (Schrägbild)


def P(x, y, z):
    """x: Anteil Länge, y: Anteil Breite, z: Anteil Höhe (je 0 oder 1)."""
    return O + V(x * L, z * H) + y * T


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Raumdiagonale im Quader")
        X = 3.9
        A, B, C, D = P(0, 0, 0), P(1, 0, 0), P(1, 1, 0), P(0, 1, 0)
        E_, F, G, H_ = P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)

        # 1 — Quader
        sichtbar = VGroup(*[Line(p, q, stroke_width=4) for p, q in
                            [(A, B), (B, F), (F, E_), (E_, A), (B, C), (C, G), (G, F), (G, H_), (H_, E_)]])
        versteckt = VGroup(*[DashedLine(p, q, stroke_width=3, color=GRAU) for p, q in [(A, D), (D, C), (D, H_)]])
        ll = formel("l", 40).move_to((A + B) / 2 + V(0, -0.35))
        lb = formel("b", 40).move_to((B + C) / 2 + V(0.3, -0.2))
        lh = formel("h", 40).move_to((C + G) / 2 + V(0.3, 0))
        d = Line(A, G, color=ROT, stroke_width=7)
        ld = formel("d", 40, color=ROT).move_to((A + G) / 2 + V(-0.3, 0.3))
        self.schritt("Ein Quader mit Länge l, Breite b und Höhe h. Gesucht ist die Raumdiagonale d.")
        self.play(Create(sichtbar), Create(versteckt), run_time=2)
        self.play(Write(ll), Write(lb), Write(lh))
        self.play(Create(d), Write(ld))
        self.pause(2.5)

        # 2 — Flächendiagonale am Boden
        boden = flaeche([A, B, C], BLAU, 0.5, randbreite=0)
        e = Line(A, C, color=BLAU, stroke_width=6)
        le = formel("e", 40, color=BLAU).move_to((A + C) / 2 + V(0.35, -0.2))
        f1 = formel("e^2 = l^2 + b^2", 44).move_to([X, 1.8, 0])
        self.schritt("Erster Schritt am Boden: Die Flächendiagonale e ist die Hypotenuse zu l und b.")
        self.play(FadeIn(boden), Create(e), Create(rechter_winkel(B, A, C, 0.25)))
        self.play(Write(le), Write(f1))
        self.pause(3)

        # 3 — zweites Dreieck
        wand = flaeche([A, C, G], GELB, 0.55, randbreite=0)
        self.schritt("Die Höhe h steht senkrecht auf e. So entsteht ein zweites rechtwinkliges Dreieck.")
        self.play(FadeIn(wand), Create(rechter_winkel(C, A, G, 0.25)))
        self.add(e, d, sichtbar)
        self.play(Indicate(le, color=BLUE, scale_factor=1.5), Indicate(lh, scale_factor=1.5))
        self.pause(2.5)

        # 4 — d ist Hypotenuse
        f2 = formel("d^2 = e^2 + h^2", 44).move_to([X, 0.8, 0])
        self.schritt("In diesem Dreieck ist d die Hypotenuse: d² = e² + h².")
        self.play(Write(f2))
        self.pause(2.5)

        # 5 — einsetzen
        f3 = formel("d^2 = l^2 + b^2 + h^2", 44).move_to([X, -0.2, 0])
        f4 = formel(r"d = \sqrt{l^2 + b^2 + h^2}", 44).move_to([X, -1.3, 0])
        self.schritt("Für e² setzen wir l² + b² ein. Am Schluss die Wurzel ziehen.")
        self.play(TransformFromCopy(f2, f3))
        self.play(Write(f4))
        self.merksatz(f4)
        self.pause(3)

        # 6 — Beispiel
        self.schritt("Beispiel: l = 4 cm, b = 3 cm, h = 12 cm. d = √(16 + 9 + 144) = √169 = 13 cm.")
        self.pause(4)
