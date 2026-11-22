from matheo_stil import *

META = {
    "id": "pythagoras-rechnen",
    "titel": "Mit Pythagoras rechnen – Hypotenuse und Kathete",
    "lernziele": ["M2K2-2a-3", "M2K2-2a-4"],
    "uebungen": ["m2-2a-1", "m2-2b-1", "m2-2b-mix"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Die Quadrate über den Seiten zeigen die Rechnung: Für die Hypotenuse werden die Kathetenquadrate "
                "addiert, für eine Kathete wird vom Hypotenusenquadrat subtrahiert. Am Schluss die Wurzel ziehen.",
    "merksatz": "Hypotenuse: c = √(a² + b²).  Kathete: a = √(c² − b²).",
}

U = 0.45
C = V(-4.2, -0.6)                 # rechter Winkel
B = C + V(4 * U, 0)               # b = 4 liegt unten
A = C + V(0, 3 * U)               # a = 3 steht links


def haeuschen(ursprung, e1, e2, n, farbe, deckkraft):
    """n × n Einheitsquadrate, aufgespannt von den Einheitsvektoren e1, e2."""
    g = VGroup()
    for i in range(n):
        for j in range(n):
            o = ursprung + (i * e1 + j * e2) * U
            g.add(Polygon(o, o + e1 * U, o + (e1 + e2) * U, o + e2 * U, color=TINTE, stroke_width=1.5,
                          fill_color=farbe, fill_opacity=deckkraft))
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Mit Pythagoras rechnen")
        X = 3.5

        # 1 — Dreieck
        d = flaeche([C, B, A], BLAU, 0.5, randbreite=4)
        rw = rechter_winkel(C, A, B, 0.22)
        la = formel("a = 3", 34).next_to(d, LEFT, buff=0.15)
        lb = formel("b = 4", 34).next_to(d, DOWN, buff=0.15)
        lc = formel("c = \\ ?", 34, color=ROT).move_to((A + B) / 2 + V(0.55, 0.4))
        satz = formel("a^2 + b^2 = c^2", 48).move_to([X, 2.0, 0])
        self.schritt("Im rechtwinkligen Dreieck gilt a² + b² = c². Gesucht ist zuerst die Hypotenuse c.")
        self.play(DrawBorderThenFill(d), Create(rw))
        self.play(Write(la), Write(lb), Write(lc), Write(satz))
        self.pause(2.5)

        # 2 — Kathetenquadrate
        qa = haeuschen(C + V(-3 * U, 0), RIGHT, UP, 3, GELB, 0.6)
        qb = haeuschen(C + V(0, -4 * U), RIGHT, UP, 4, GRUEN, 0.5)
        na = formel("9", 44).move_to(qa)
        nb = formel("16", 44).move_to(qb)
        z1 = formel("c^2 = 3^2 + 4^2", 42).move_to([X, 0.9, 0])
        z2 = formel("c^2 = 9 + 16 = 25", 42).move_to([X, 0.1, 0])
        self.schritt("Die Quadrate über den Katheten haben 9 und 16 Häuschen.")
        self.play(FadeOut(la, lb), FadeIn(qa, lag_ratio=0.05), run_time=1.2)
        self.play(FadeIn(qb, lag_ratio=0.03), run_time=1.2)
        self.play(FadeIn(na, nb), Write(z1))
        self.pause(2)

        # 3 — Hypotenusenquadrat
        e1 = (B - A) / (5 * U)
        e2 = V(0.6, 0.8)
        qc = haeuschen(A, e1, e2, 5, ROT, 0.4)
        nc = formel("25", 48).move_to(qc)
        z3 = formel(r"c = \sqrt{25} = 5", 46).move_to([X, -0.8, 0])
        self.schritt("Zusammen 25 Häuschen: so gross ist das Quadrat über c. Seine Seite ist die Wurzel.")
        self.play(Write(z2))
        self.play(FadeOut(lc), FadeIn(qc, lag_ratio=0.02), run_time=1.5)
        self.play(FadeIn(nc), Write(z3))
        self.pause(3)

        # 4 — Kathete gesucht
        k1 = formel("b^2 = c^2 - a^2", 42).move_to([X, 0.9, 0])
        k2 = formel("b^2 = 25 - 9 = 16", 42).move_to([X, 0.1, 0])
        k3 = formel(r"b = \sqrt{16} = 4", 46).move_to([X, -0.8, 0])
        frage = formel("?", 60, color=ROT).move_to(qb)
        self.schritt("Umgekehrt: c = 5 und a = 3 sind bekannt, die Kathete b ist gesucht.")
        self.play(FadeOut(z1, z2, z3), FadeOut(qb, nb))
        self.play(FadeIn(frage), Write(k1))
        self.pause(2.5)

        # 5 — subtrahieren
        self.schritt("Vom grossen Quadrat das bekannte kleine abziehen: 25 − 9 = 16. Dann die Wurzel.")
        self.play(Indicate(nc, color=ROT), Indicate(na, color=TINTE))
        self.play(Write(k2))
        self.play(FadeOut(frage), FadeIn(qb, lag_ratio=0.03), FadeIn(nb))
        self.play(Write(k3))
        self.pause(3)

        # 6 — Merksatz
        m1 = formel(r"c = \sqrt{a^2 + b^2}", 44)
        m2 = formel(r"a = \sqrt{c^2 - b^2}", 44)
        merk = VGroup(m1, m2).arrange(DOWN, buff=0.45).move_to([X, 0.0, 0])
        self.schritt("Hypotenuse: Quadrate addieren. Kathete: vom Hypotenusenquadrat subtrahieren.")
        self.play(FadeOut(k1, k2, k3), FadeIn(merk))
        self.merksatz(merk)
        self.pause(3.5)
