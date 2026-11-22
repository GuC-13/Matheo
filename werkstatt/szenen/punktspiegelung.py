from matheo_stil import *

META = {
    "id": "punktspiegelung",
    "titel": "Punktspiegelung – durch das Zentrum auf die andere Seite",
    "lernziele": ["M1K1-1d-1"],
    "uebungen": ["1d-1", "1d-spiegelzentrum"],
    "kernidee": "Jeden Punkt mit dem Zentrum Z verbinden und die Strecke hinter Z gleich lang verlängern. "
                "Die Bildfigur ist um 180° um Z gedreht.",
    "merksatz": "Jeder Punkt geht durch Z hindurch gleich weit auf die andere Seite. AZ = ZA'.",
}

Z = V(-3.0, 0.1)
P = {"A": V(-5.5, 1.1), "B": V(-4.0, 2.3), "C": V(-4.5, 0.55)}
BILD = {k: 2 * Z - p for k, p in P.items()}
VERS = {"A": V(-0.35, 0.1), "B": V(0, 0.35), "C": V(0.05, -0.38)}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Am Punkt spiegeln")
        X = 3.4
        dr = Polygon(*P.values(), color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.45)
        lbl = VGroup(*[formel(k, 34).move_to(p + VERS[k]) for k, p in P.items()])
        z = punkt(Z, ROT, 0.1)
        lz = formel("Z", 36, color=ROT).move_to(Z + V(0.35, 0.25))

        # 1
        self.schritt("Wir spiegeln das Dreieck am Punkt Z. Z heisst Spiegelzentrum.")
        self.play(FadeIn(dr), Write(lbl))
        self.play(FadeIn(z), Write(lz))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Von A eine gerade Linie durch Z ziehen – und hinter Z weiter.")
        a, a2 = P["A"], BILD["A"]
        la = DashedLine(a, a2, color=GRAU, stroke_width=3)
        self.play(Create(la), run_time=1.3)
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Hinter Z gleich weit abmessen wie von A bis Z. Dort liegt A'.")
        d = np.linalg.norm(a - Z)
        w = np.arctan2(*(a2 - Z)[1::-1])
        bo = Arc(d, w - 0.25, 0.5, arc_center=Z, color=VIOLETT, stroke_width=4)
        self.play(Create(Line(a, Z, color=VIOLETT, stroke_width=6)))
        self.play(Create(bo))
        self.play(TransformFromCopy(Line(a, Z, color=VIOLETT, stroke_width=6), Line(Z, a2, color=VIOLETT, stroke_width=6)))
        self.play(FadeIn(punkt(a2, BLAU, 0.09)), Write(formel("A'", 34).move_to(a2 + V(0.15, -0.42))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Genauso mit B und mit C. So entstehen B' und C'.")
        for k in ("B", "C"):
            p, q = P[k], BILD[k]
            self.play(Create(DashedLine(p, q, color=GRAU, stroke_width=3)), run_time=0.8)
            self.play(FadeIn(punkt(q, BLAU, 0.09)), Write(formel(k + "'", 34).move_to(q - VERS[k])), run_time=0.6)
        self.pause(1.5)

        # 5
        self.schritt("Bildpunkte verbinden. Das Bild steht auf dem Kopf: eine halbe Drehung um Z.")
        bild = Polygon(*BILD.values(), color=TINTE, stroke_width=4, fill_color=GRUEN, fill_opacity=0.45)
        kopie = dr.copy()
        self.play(Rotate(kopie, PI, about_point=Z), run_time=2.0)
        self.play(FadeIn(bild), FadeOut(kopie))
        dreh = formel(r"\text{halbe Drehung} = 180^\circ", 40, color=ROT).move_to(V(X, 1.6))
        self.play(Write(dreh))
        self.pause(2.5)

        # 6
        gl = formel(r"\overline{AZ} = \overline{ZA'}", 48, color=VIOLETT).move_to(V(X, 0.3))
        self.schritt("Merke: Jeder Punkt geht durch Z hindurch gleich weit auf die andere Seite.")
        self.play(Write(gl))
        self.merksatz(gl, ROT)
        self.pause(3.5)
