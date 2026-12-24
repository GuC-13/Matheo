from matheo_stil import *

META = {
    "id": "umkreis-dreieck",
    "titel": "Umkreis eines Dreiecks – mit zwei Mittelsenkrechten",
    "lernziele": ["M2K6-6b-2"],
    "uebungen": ["1c-konstruktion"],
    "kernidee": "Jeder Punkt auf der Mittelsenkrechten von AB ist von A und B gleich weit weg. Der Schnittpunkt zweier "
                "Mittelsenkrechten ist von allen drei Ecken gleich weit weg: das Zentrum des Umkreises.",
    "merksatz": "Mittelsenkrechten schneiden sich im Umkreismittelpunkt U.",
}

A, B, C = V(-5.4, -1.6), V(-1.4, -1.6), V(-4.2, 1.2)


def mitte_senk(p, q, laenge=2.2):
    m = (p + q) / 2
    d = q - p
    n = V(-d[1], d[0]) / np.linalg.norm(d)
    return m, Line(m - n * laenge, m + n * laenge, color=ROT, stroke_width=3)


def schnitt(p, q, r, s):
    m1, m2 = (p + q) / 2, (r + s) / 2
    d1, d2 = q - p, s - r
    M = np.array([[d1[0], d1[1]], [d2[0], d2[1]]])
    b = np.array([d1 @ m1, d2 @ m2])
    x = np.linalg.solve(M, b)
    return V(x[0], x[1])


U = schnitt(A, B, B, C)
RU = np.linalg.norm(A - U)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Umkreis")
        X = 3.4
        dr = Polygon(A, B, C, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.2)
        lab = VGroup(formel("A", 34).move_to(A + V(-0.3, -0.25)), formel("B", 34).move_to(B + V(0.3, -0.25)),
                     formel("C", 34).move_to(C + V(-0.1, 0.35)))

        # 1
        self.schritt("Wir suchen einen Kreis, der genau durch alle drei Ecken des Dreiecks geht.")
        self.play(Create(dr), Write(lab))
        self.pause(2.5)

        # 2
        m1, s1 = mitte_senk(A, B, 1.0)
        s1 = Line(m1 + V(0, -0.5), m1 + V(0, 3.6), color=ROT, stroke_width=3)
        self.schritt("Schritt 1: Mittelsenkrechte von AB. Ihre Punkte sind von A und B gleich weit weg.")
        self.play(Create(s1))
        self.play(Create(rechter_winkel(m1, B, m1 + V(0, 1), 0.22)))
        self.pause(2.5)

        # 3
        m2, s2 = mitte_senk(B, C, 2.4)
        self.schritt("Schritt 2: Auch die Mittelsenkrechte von BC. Wo sie sich kreuzen, liegt der Punkt U.")
        self.play(Create(s2))
        self.play(FadeIn(punkt(U, ROT, 0.1)), Write(formel("U", 36, color=ROT).move_to(U + V(0.66, 0.17))))
        self.pause(2.5)

        # 4
        radien = VGroup(*[DashedLine(U, p, color=VIOLETT, stroke_width=3) for p in (A, B, C)])
        self.schritt("U ist von A, B und C gleich weit weg. Diese Länge ist der Radius.")
        self.play(Create(radien))
        gl = formel(r"\overline{UA} = \overline{UB} = \overline{UC}", 42, color=VIOLETT).move_to(V(X, 1.2))
        self.play(Write(gl))
        self.pause(2.5)

        # 5
        k = Circle(RU, color=GRUEN, stroke_width=5).move_to(U)
        self.schritt("Schritt 3: Zirkel in U einstechen, bis A öffnen und den Kreis zeichnen. Er trifft alle Ecken.")
        self.play(Create(k), run_time=2.0)
        self.pause(2.5)

        # 6
        t = Text("Umkreis-Mitte U =\nKreuzung der\nMittelsenkrechten", font_size=28).move_to(V(X, -0.6))
        self.schritt("Merke: Der Umkreismittelpunkt ist der Schnittpunkt der Mittelsenkrechten.")
        self.play(FadeIn(t))
        self.merksatz(t, GRUEN)
        self.pause(3.5)
