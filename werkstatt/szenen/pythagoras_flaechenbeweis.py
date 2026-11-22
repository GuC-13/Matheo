from matheo_stil import *

META = {
    "id": "pythagoras-flaechenbeweis",
    "titel": "Satz des Pythagoras – warum er stimmt",
    "lernziele": ["M2K2-2a-2"],
    "uebungen": ["m2-2a-1"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Vier gleiche rechtwinklige Dreiecke in einem Quadrat: einmal bleibt c² frei, "
                "nach dem Verschieben bleiben a² und b² frei. Die freie Fläche ist beide Male gleich gross.",
    "merksatz": "Im rechtwinkligen Dreieck gilt: a² + b² = c² (c ist die Hypotenuse).",
}

A, B = 1.5, 2.0          # Katheten in Bildeinheiten (c = 2.5)
S = A + B


class Clip(MatheoSzene):
    def dreiecke(self, ox, oy):
        """Vier Dreiecke im Quadrat mit linker unterer Ecke (ox, oy); in der Mitte bleibt c² frei."""
        P = lambda x, y: (ox + x, oy + y)
        ecken = [
            [P(0, 0), P(A, 0), P(0, B)],
            [P(A, 0), P(S, 0), P(S, A)],
            [P(S, A), P(S, S), P(B, S)],
            [P(B, S), P(0, S), P(0, B)],
        ]
        return VGroup(*[flaeche(e, BLAU, 0.5) for e in ecken])

    def construct(self):
        self.titel("Satz des Pythagoras")

        # 1 — das Dreieck
        d = flaeche([(0, 0), (A, 0), (0, B)], BLAU, 0.5).scale(1.5).move_to(ORIGIN + UP * 0.3)
        ul, ur, ob = d.get_vertices()[0], d.get_vertices()[1], d.get_vertices()[2]
        winkel = Square(0.3, color=TINTE, stroke_width=3).move_to(ul + np.array([0.15, 0.15, 0]))
        la = formel("a").next_to(d, DOWN, buff=0.2)
        lb = formel("b").next_to(d, LEFT, buff=0.2)
        lc = formel("c", color=ROT).move_to((ur + ob) / 2 + np.array([0.3, 0.25, 0]))
        self.schritt("Ein rechtwinkliges Dreieck: Katheten a und b, Hypotenuse c.")
        self.play(DrawBorderThenFill(d), run_time=1.2)
        self.play(Create(winkel), Write(la), Write(lb), Write(lc))
        self.pause(2.5)

        # 2 — vier Dreiecke im Quadrat
        ox, oy = -4.6, -0.8
        links = self.dreiecke(ox, oy)
        q_links = Square(S, color=TINTE, stroke_width=4).move_to([ox + S / 2, oy + S / 2, 0])
        self.schritt("Vier gleiche Dreiecke passen in ein Quadrat mit der Seitenlänge a + b.")
        self.play(FadeOut(winkel, la, lb, lc), ReplacementTransform(d, links[0]), run_time=1.2)
        self.play(Create(q_links), run_time=0.8)
        for i in (1, 2, 3):
            self.play(TransformFromCopy(links[i - 1], links[i]), run_time=0.7)
        ma = formel("a", 34).next_to(links[0], DOWN, buff=0.12)
        mb = formel("b", 34).next_to(links[1], DOWN, buff=0.12)
        self.play(FadeIn(ma, mb))
        self.pause(2)

        # 3 — in der Mitte bleibt c²
        mitte = flaeche([(ox + A, oy), (ox + S, oy + A), (ox + B, oy + S), (ox, oy + B)], ROT, 0.45)
        c2 = formel("c^2", 54).move_to(mitte)
        self.schritt("In der Mitte bleibt ein Quadrat frei. Seine Seite ist c, seine Fläche c².")
        self.play(FadeIn(mitte), Write(c2))
        self.pause(3)

        # 4 — gleiches Quadrat rechts, Dreiecke verschieben
        dx = 5.7
        rechts = self.dreiecke(ox + dx, oy)
        q_rechts = q_links.copy().shift(RIGHT * dx)
        self.schritt("Dasselbe Quadrat noch einmal – jetzt verschieben wir drei Dreiecke.")
        self.play(TransformFromCopy(q_links, q_rechts), TransformFromCopy(links, rechts), run_time=1.5)
        self.pause(1)
        self.play(rechts[2].animate.shift([-B, -A, 0]), run_time=1.2)
        self.play(rechts[1].animate.shift([0, B, 0]), run_time=1.2)
        self.play(rechts[3].animate.shift([A, 0, 0]), run_time=1.2)
        self.pause(1)

        # 5 — a² und b² bleiben frei
        rx = ox + dx
        qa = flaeche([(rx, oy + B), (rx + A, oy + B), (rx + A, oy + S), (rx, oy + S)], GELB, 0.6)
        qb = flaeche([(rx + A, oy), (rx + S, oy), (rx + S, oy + B), (rx + A, oy + B)], GRUEN, 0.5)
        a2 = formel("a^2", 48).move_to(qa)
        b2 = formel("b^2", 54).move_to(qb)
        self.schritt("Jetzt bleiben zwei Quadrate frei: a² und b².")
        self.play(FadeIn(qa), Write(a2))
        self.play(FadeIn(qb), Write(b2))
        self.pause(2.5)

        # 6 — Vergleich
        gl = formel("a^2", 60), formel("+", 60), formel("b^2", 60), formel("=", 60), formel("c^2", 60)
        satz = VGroup(*gl).arrange(RIGHT, buff=0.25).move_to([0, -2.15, 0])
        self.schritt("Gleiches Quadrat, gleiche vier Dreiecke – also ist die freie Fläche gleich gross.")
        self.play(TransformFromCopy(a2, gl[0]), TransformFromCopy(b2, gl[2]), FadeIn(gl[1]), run_time=1.2)
        self.play(TransformFromCopy(c2, gl[4]), FadeIn(gl[3]), run_time=1.2)
        self.merksatz(satz)
        self.pause(3.5)
