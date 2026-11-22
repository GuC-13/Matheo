from matheo_stil import *

META = {
    "id": "thales-halbkreis",
    "titel": "Satz des Thales – der rechte Winkel im Halbkreis",
    "lernziele": ["M2K2-2a-1"],
    "uebungen": ["m2-2a-thales", "m2-2a-thales-tf"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Der Radius MC teilt das Dreieck ABC in zwei gleichschenklige Dreiecke. "
                "Bei C liegen darum α und β nebeneinander, und die Winkelsumme erzwingt α + β = 90°.",
    "merksatz": "Liegt C auf dem Halbkreis über AB, so hat das Dreieck ABC bei C einen rechten Winkel.",
}

R = 2.8
M = V(-3.2, -1.5)
A, B = M + V(-R, 0), M + V(R, 0)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Satz des Thales")
        th = ValueTracker(60 * DEGREES)
        C = lambda: M + R * V(np.cos(th.get_value()), np.sin(th.get_value()))

        # 1 — Halbkreis
        ab = Line(A, B, stroke_width=4)
        bogen = Arc(radius=R, start_angle=0, angle=PI, arc_center=M, color=GRAU, stroke_width=4)
        pm = punkt(M)
        la = formel("A", 40).next_to(A, DOWN, buff=0.15)
        lb = formel("B", 40).next_to(B, DOWN, buff=0.15)
        lm = formel("M", 40).next_to(M, DOWN, buff=0.15)
        self.schritt("Über der Strecke AB steht ein Halbkreis. M ist der Mittelpunkt.")
        self.play(Create(ab), FadeIn(la, lb))
        self.play(FadeIn(pm, lm), Create(bogen), run_time=1.5)
        self.pause(2)

        # 2 — Punkt C
        dreieck = always_redraw(lambda: Polygon(A, B, C(), color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.35))
        pc = always_redraw(lambda: punkt(C(), ROT, 0.09))
        lc = always_redraw(lambda: formel("C", 40).move_to(M + (R + 0.4) * V(np.cos(th.get_value()), np.sin(th.get_value()))))
        self.schritt("Ein Punkt C auf dem Halbkreis bildet mit A und B ein Dreieck.")
        self.play(FadeIn(dreieck), FadeIn(pc, lc))
        self.pause(2)

        # 3 — C wandert
        rw = always_redraw(lambda: rechter_winkel(C(), A, B, 0.32, ROT, 4))
        g = formel(r"\gamma = 90^\circ", 52, color=ROT).move_to([3.7, 1.7, 0])
        self.schritt("C wandert auf dem Halbkreis – der Winkel bei C bleibt immer 90°.")
        self.play(Create(rw), Write(g))
        self.play(th.animate.set_value(130 * DEGREES), run_time=2.2)
        self.play(th.animate.set_value(35 * DEGREES), run_time=2.8)
        self.play(th.animate.set_value(70 * DEGREES), run_time=1.6)
        self.pause(1.5)
        for m in (dreieck, pc, lc, rw):
            m.clear_updaters()
        c = C()

        # 4 — Radius MC
        mc = Line(M, c, color=ROT, stroke_width=5)
        r1 = formel("r", 36, color=ROT).move_to((A + M) / 2 + V(0, -0.3))
        r2 = formel("r", 36, color=ROT).move_to((B + M) / 2 + V(0, -0.3))
        r3 = formel("r", 36, color=ROT).move_to((M + c) / 2 + V(0.28, 0))
        self.schritt("Warum? Die Strecke MC ist ein Radius – genau wie MA und MB.")
        self.play(FadeOut(rw), Create(mc))
        self.play(Write(r1), Write(r2), Write(r3))
        self.pause(2.5)

        # 5 — zwei gleichschenklige Dreiecke
        d1 = flaeche([A, M, c], GELB, 0.6, randbreite=4)
        d2 = flaeche([M, B, c], GRUEN, 0.5, randbreite=4)
        wa = winkelbogen(A, B, c, 0.75, TINTE), winkelbogen(c, A, M, 0.75, TINTE)
        wb = winkelbogen(B, A, c, 0.6, TINTE), winkelbogen(c, M, B, 0.6, TINTE)
        ta = formel(r"\alpha", 36).move_to(winkelmitte(A, B, c, 1.05)), formel(r"\alpha", 36).move_to(winkelmitte(c, A, M, 1.05))
        tb = formel(r"\beta", 36).move_to(winkelmitte(B, A, c, 0.9)), formel(r"\beta", 36).move_to(winkelmitte(c, M, B, 0.9))
        g2 = formel(r"\gamma = \alpha + \beta", 52, color=ROT).move_to([3.7, 1.7, 0])
        self.schritt("Zwei gleichschenklige Dreiecke: In jedem sind die beiden Basiswinkel gleich.")
        self.play(FadeOut(dreieck), FadeIn(d1), FadeIn(d2))
        self.add(mc, pc, pm)
        self.play(Create(wa[0]), Create(wa[1]), Write(ta[0]), Write(ta[1]))
        self.play(Create(wb[0]), Create(wb[1]), Write(tb[0]), Write(tb[1]))
        self.play(ReplacementTransform(g, g2))
        self.pause(2.5)

        # 6 — Winkelsumme
        z1 = formel(r"\alpha + \beta + (\alpha + \beta) = 180^\circ", 40).move_to([3.7, 0.5, 0])
        z2 = formel(r"\alpha + \beta = 90^\circ", 52).move_to([3.7, -0.8, 0])
        self.schritt("Winkelsumme im Dreieck ABC: α + β + (α + β) = 180°. Also ist α + β = 90°.")
        self.play(Write(z1))
        self.pause(1.5)
        self.play(TransformFromCopy(z1, z2))
        self.merksatz(z2)
        self.pause(3.5)
