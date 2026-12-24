from matheo_stil import *

META = {
    "id": "hoehen-dreieck",
    "titel": "Die Höhen eines Dreiecks – senkrecht zur Gegenseite",
    "lernziele": ["M1K7-7c-3"],
    "uebungen": ["7c-hoehe"],
    "kernidee": "Eine Höhe geht von einer Ecke senkrecht auf die gegenüberliegende Seite. Jedes Dreieck hat drei "
                "Höhen; sie schneiden sich im Höhenschnittpunkt H. Bei stumpfwinkligen Dreiecken liegt H aussen.",
    "merksatz": "Höhe = von der Ecke senkrecht auf die Gegenseite. Drei Höhen treffen sich in H.",
}

A, B, C = V(-5.8, -1.9), V(-0.6, -1.9), V(-2.4, 1.9)


def fuss(p, q, r):
    """Fusspunkt des Lots von r auf die Gerade pq."""
    d = q - p
    t = ((r - p) @ d) / (d @ d)
    return p + t * d


def hpunkt():
    fa, fb = fuss(B, C, A), fuss(A, C, B)
    d1, d2 = fa - A, fb - B
    M = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]])
    s = np.linalg.solve(M, (B - A)[:2])
    return A + s[0] * d1


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Höhen im Dreieck")
        X = 3.6
        dr = Polygon(A, B, C, color=TINTE, stroke_width=4, fill_color=BLAU, fill_opacity=0.2)
        lab = VGroup(formel("A", 32).next_to(A, DL, 0.08), formel("B", 32).next_to(B, DR, 0.08),
                     formel("C", 32).next_to(C, UP, 0.1))

        # 1
        self.schritt("Eine Höhe startet in einer Ecke und geht senkrecht auf die gegenüberliegende Seite.")
        self.play(Create(dr), Write(lab))
        self.pause(1.5)

        # 2
        Fc = fuss(A, B, C)
        self.schritt("Schritt 1: Von C senkrecht hinunter auf die Seite c. Das Geodreieck hilft!")
        hc = Line(C, Fc, color=ROT, stroke_width=4)
        self.play(Create(hc))
        self.play(Create(rechter_winkel(Fc, B, C, 0.25, ROT)), Write(formel("h_c", 32, color=ROT).move_to(Fc + V(-0.3, 0.6))))
        self.pause(2.0)

        # 3
        Fa, Fb = fuss(B, C, A), fuss(A, C, B)
        self.schritt("Schritt 2: Genauso von A auf die Seite a und von B auf die Seite b.")
        ha = Line(A, Fa, color=GRUEN, stroke_width=4)
        hb = Line(B, Fb, color=VIOLETT, stroke_width=4)
        self.play(Create(ha), Create(rechter_winkel(Fa, C, A, 0.22, GRUEN)))
        self.play(Create(hb), Create(rechter_winkel(Fb, A, B, 0.22, VIOLETT)))
        self.pause(2.0)

        # 4
        H = hpunkt()
        self.schritt("Schritt 3: Alle drei Höhen treffen sich in einem Punkt: dem Höhenschnittpunkt H.")
        self.play(FadeIn(punkt(H, TINTE, 0.1)), Write(formel("H", 34).move_to(H + V(0.62, -0.1))))
        self.play(Flash(H, color=GELB))
        self.pause(2.0)

        # 5
        t = Text("Bei stumpfwinkligen\nDreiecken liegt H\nausserhalb.", font_size=26).move_to(V(X, 1.4))
        self.schritt("Bei stumpfwinkligen Dreiecken liegt H ausserhalb – dann die Seiten verlängern.")
        self.play(FadeIn(t))
        self.pause(2.5)

        # 6
        m = Text("Höhe: von der Ecke\nsenkrecht auf die Gegenseite", font_size=28).move_to(V(X, -0.6))
        self.schritt("Merke: Eine Höhe geht von der Ecke senkrecht auf die Gegenseite. Alle drei treffen sich in H.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
