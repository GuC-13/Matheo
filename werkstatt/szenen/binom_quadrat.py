from matheo_stil import *

META = {
    "id": "binom-flaechenbild",
    "titel": "(a + b)² als Fläche – die erste binomische Formel",
    "lernziele": ["M3K3-3b-1", "M3K3-3b-2"],
    "uebungen": ["m3-3b-3", "m3-3b-2"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Ein Quadrat mit der Seite a + b zerfällt in a², zweimal a·b und b². "
                "Produkt (a + b)² und Summe a² + 2ab + b² beschreiben dieselbe Fläche.",
    "merksatz": "(a + b)² = a² + 2ab + b² – das «2ab» sind die zwei Rechtecke.",
}

A, B = 2.3, 1.3
S = A + B
OX, OY = -5.9, -1.3


def P(x, y):
    return (OX + x, OY + y)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die erste binomische Formel")

        # 1 — grosses Quadrat
        q = Square(S, color=TINTE, stroke_width=5).move_to([OX + S / 2, OY + S / 2, 0])
        unten = formel("a + b", 40).next_to(q, DOWN, buff=0.25)
        links = formel("a + b", 40).rotate(PI / 2).next_to(q, LEFT, buff=0.25)
        z1 = formel("(a+b)^2", 56).move_to([2.6, 1.9, 0])
        self.schritt("Ein Quadrat mit der Seitenlänge a + b. Seine Fläche ist (a + b)².")
        self.play(Create(q), run_time=1)
        self.play(Write(unten), Write(links))
        self.play(Write(z1))
        self.pause(2.5)

        # 2 — teilen
        t1 = Line([OX + A, OY, 0], [OX + A, OY + S, 0], stroke_width=4)
        t2 = Line([OX, OY + A, 0], [OX + S, OY + A, 0], stroke_width=4)
        ua = formel("a", 40).move_to([OX + A / 2, OY - 0.4, 0])
        ub = formel("b", 40).move_to([OX + A + B / 2, OY - 0.4, 0])
        la = formel("a", 40).move_to([OX - 0.4, OY + A / 2, 0])
        lb = formel("b", 40).move_to([OX - 0.4, OY + A + B / 2, 0])
        self.schritt("Wir teilen jede Seite in a und b. So entstehen vier Teilflächen.")
        self.play(FadeOut(unten, links), FadeIn(ua, ub, la, lb))
        self.play(Create(t1), Create(t2))
        fa = flaeche([P(0, 0), P(A, 0), P(A, A), P(0, A)], GELB, 0.6)
        fb = flaeche([P(A, A), P(S, A), P(S, S), P(A, S)], GRUEN, 0.55)
        r1 = flaeche([P(A, 0), P(S, 0), P(S, A), P(A, A)], BLAU, 0.45)
        r2 = flaeche([P(0, A), P(A, A), P(A, S), P(0, S)], BLAU, 0.45)
        ta = formel("a^2", 52).move_to(fa)
        tb = formel("b^2", 44).move_to(fb)
        tr1 = formel("ab", 44).move_to(r1)
        tr2 = formel("ab", 44).move_to(r2)
        self.play(FadeIn(fa), Write(ta))
        self.play(FadeIn(r1), Write(tr1), FadeIn(r2), Write(tr2))
        self.play(FadeIn(fb), Write(tb))
        self.remove(q, t1, t2)
        self.pause(2)

        # 3 — Teile auseinander, Summe aufschreiben
        z2 = MathTex("=", "a^2", "+", "ab", "+", "ab", "+", "b^2", font_size=56)
        z2.next_to(z1, DOWN, buff=0.6).align_to(z1, LEFT).shift(LEFT * 0.9)
        self.schritt("Einzeln: ein Quadrat a², zwei Rechtecke a·b und ein Quadrat b².")
        e = 0.14
        self.play(VGroup(fa, ta).animate.shift([-e, -e, 0]), VGroup(fb, tb).animate.shift([e, e, 0]),
                  VGroup(r1, tr1).animate.shift([e, -e, 0]), VGroup(r2, tr2).animate.shift([-e, e, 0]),
                  ua.animate.shift([-e, -e, 0]), ub.animate.shift([e, -e, 0]),
                  la.animate.shift([-e, -e, 0]), lb.animate.shift([-e, e, 0]))
        self.play(FadeIn(z2[0]), TransformFromCopy(ta, z2[1]))
        self.play(FadeIn(z2[2]), TransformFromCopy(tr1, z2[3]), FadeIn(z2[4]), TransformFromCopy(tr2, z2[5]))
        self.play(FadeIn(z2[6]), TransformFromCopy(tb, z2[7]))
        self.pause(2.5)

        # 4 — zwei Rechtecke zusammenfassen
        z3 = MathTex("=", "a^2", "+", "2ab", "+", "b^2", font_size=56)
        z3.next_to(z2, DOWN, buff=0.6).align_to(z2, LEFT)
        self.schritt("Die zwei Rechtecke sind gleich gross: ab + ab = 2ab.")
        self.play(Indicate(r1, color=BLAU, scale_factor=1.08), Indicate(r2, color=BLAU, scale_factor=1.08),
                  Indicate(VGroup(z2[3], z2[5]), color=BLAU))
        self.play(FadeIn(z3[0]), TransformFromCopy(z2[1], z3[1]), FadeIn(z3[2]),
                  TransformFromCopy(VGroup(z2[3], z2[5]), z3[3]), FadeIn(z3[4]), TransformFromCopy(z2[7], z3[5]))
        self.pause(2.5)

        # 5 — Probe
        self.schritt("Probe mit a = 3 und b = 2:  5² = 25  und  9 + 12 + 4 = 25.")
        self.pause(3.5)

        # 6 — Merksatz
        satz = formel("(a+b)^2 = a^2 + 2ab + b^2", 54).move_to([2.6, 0.2, 0])
        self.schritt("Produkt und Summe beschreiben dieselbe Fläche.")
        self.play(FadeOut(z2), FadeOut(z3), ReplacementTransform(z1, satz))
        self.merksatz(satz)
        self.pause(3.5)
