from matheo_stil import *

META = {
    "id": "mittelsenkrechte-konstruieren",
    "titel": "Mittelsenkrechte – mit Zirkel und Lineal",
    "lernziele": ["M1K1-1c-2"],
    "uebungen": ["1c-konstruktion"],
    "kernidee": "Um A und B je zwei gleich grosse Bögen schlagen (Zirkel mehr als halb so weit offen wie AB). "
                "Die Gerade durch die beiden Schnittpunkte ist die Mittelsenkrechte. Jeder Punkt darauf ist von A und B gleich weit weg.",
    "merksatz": "Zwei gleich grosse Bögen um A und um B schlagen, die Schnittpunkte verbinden.",
}

A, B = V(-5.0, 0.0), V(-1.0, 0.0)
R = 2.6
DY = np.sqrt(R ** 2 - 2.0 ** 2)
S1, S2 = V(-3.0, DY), V(-3.0, -DY)


def boegen(z, rechts):
    w = np.arctan2(DY, 2.0)
    if rechts:          # Bogen um A Richtung rechts
        return VGroup(Arc(R, w - 0.35, 0.7, arc_center=z, color=VIOLETT, stroke_width=4),
                      Arc(R, -w - 0.35, 0.7, arc_center=z, color=VIOLETT, stroke_width=4))
    return VGroup(Arc(R, PI - w - 0.35, 0.7, arc_center=z, color=GRUEN, stroke_width=4),
                  Arc(R, PI + w - 0.35, 0.7, arc_center=z, color=GRUEN, stroke_width=4))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Mittelsenkrechte")
        X = 3.4
        ab = Line(A, B, stroke_width=5)
        pa, pb = punkt(A), punkt(B)
        la = formel("A", 40).move_to(A + V(-0.35, -0.3))
        lb = formel("B", 40).move_to(B + V(0.35, -0.3))

        # 1
        self.schritt("Wir suchen die Linie, die die Strecke AB genau in der Mitte senkrecht schneidet.")
        self.play(Create(ab), FadeIn(pa), FadeIn(pb), Write(la), Write(lb))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Zirkel in A einstechen, mehr als halb so weit wie AB öffnen. Bogen oben und unten.")
        rad = DashedLine(A, S1, color=VIOLETT, stroke_width=3)
        self.play(Create(rad))
        ba = boegen(A, True)
        self.play(Create(ba), run_time=1.5)
        self.play(FadeOut(rad))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Zirkel gleich weit offen lassen. In B einstechen und auch zwei Bögen zeichnen.")
        rad2 = DashedLine(B, S1, color=GRUEN, stroke_width=3)
        self.play(Create(rad2))
        bb = boegen(B, False)
        self.play(Create(bb), run_time=1.5)
        self.play(FadeOut(rad2))
        self.play(FadeIn(punkt(S1, ROT, 0.09)), FadeIn(punkt(S2, ROT, 0.09)))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Die zwei Kreuzungspunkte mit dem Lineal verbinden. Das ist die Mittelsenkrechte.")
        ms = Line(S2 + V(0, -0.35), S1 + V(0, 0.9), color=ROT, stroke_width=5)
        self.play(Create(ms))
        m = V(-3.0, 0.0)
        self.play(Create(rechter_winkel(m, B, S1)), FadeIn(punkt(m, ROT)))
        sm = formel("M", 36, color=ROT).move_to(m + V(-0.3, -0.3))
        self.play(Write(sm))
        self.pause(2.5)

        # 5 – gleich weit weg
        self.schritt("Jeder Punkt auf dieser Linie ist von A und von B gleich weit weg.")
        y = ValueTracker(1.6)
        p = always_redraw(lambda: punkt(V(-3.0, y.get_value()), BLAU, 0.09))
        l1 = always_redraw(lambda: Line(A, V(-3.0, y.get_value()), color=BLAU, stroke_width=4))
        l2 = always_redraw(lambda: Line(B, V(-3.0, y.get_value()), color=BLAU, stroke_width=4))
        self.play(Create(l1), Create(l2), FadeIn(p))
        gl = formel(r"\overline{PA} = \overline{PB}", 48, color=BLAU).move_to(V(X, 0.8))
        lp = always_redraw(lambda: formel("P", 36, color=BLAU).move_to(V(-3.27, y.get_value() - 0.42)))
        self.add(lp)
        self.play(Write(gl))
        self.play(y.animate.set_value(-1.4), run_time=2.0)
        self.play(y.animate.set_value(0.9), run_time=1.5)
        for o in (p, l1, l2, lp):
            o.clear_updaters()
        self.pause(1.5)

        # 6
        self.schritt("Merke: Zwei gleich grosse Bögen um A und um B schlagen, die Kreuzungspunkte verbinden.")
        self.merksatz(gl, ROT)
        self.pause(3.5)
