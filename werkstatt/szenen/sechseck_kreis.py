from matheo_stil import *

META = {
    "id": "sechseck-im-kreis",
    "titel": "Regelmässiges Sechseck – sechsmal den Radius abtragen",
    "lernziele": ["M2K6-6a-2"],
    "uebungen": ["m2-6a-u"],
    "kernidee": "Den Radius kann man genau sechsmal auf dem Kreis abtragen. Die Punkte bilden ein regelmässiges Sechseck "
                "mit Umfang 6 · r = 3 · d. Der Kreis ist etwas länger – darum ist π etwas mehr als 3.",
    "merksatz": "Sechseck: Umfang 6 · r = 3 · d. Kreis: Umfang π · d, also π > 3.",
}

GOLD = "#C2850C"
M = V(-3.6, 0.1)
R = 2.0
P = [M + R * V(np.cos(PI / 2 - k * PI / 3), np.sin(PI / 2 - k * PI / 3)) for k in range(6)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ein Sechseck im Kreis")
        X = 3.4
        kreis = Circle(R, color=TINTE, stroke_width=4).move_to(M)
        rad = Line(M, P[0], color=ROT, stroke_width=4)
        lr = formel("r", 36, color=ROT).move_to((M + P[0]) / 2 + V(-0.25, 0))

        # 1
        self.schritt("Ein Kreis mit Radius r. Wir zeichnen ein Sechseck mit lauter gleichen Seiten hinein.")
        self.play(Create(kreis), FadeIn(punkt(M)))
        self.play(Create(rad), Write(lr))
        self.pause(2.5)

        # 2
        def bogen(k):
            z = P[k]
            w = np.arctan2(*(P[(k + 1) % 6] - z)[1::-1])
            return Arc(R, w - 0.3, 0.6, arc_center=z, color=VIOLETT, stroke_width=4)

        self.schritt("Schritt 1: Zirkel so weit öffnen wie r. Oben einstechen und einen Bogen auf den Kreis machen.")
        self.play(FadeIn(punkt(P[0], VIOLETT, 0.09)))
        self.play(Create(bogen(0)))
        self.play(FadeIn(punkt(P[1], VIOLETT, 0.09)))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Im neuen Punkt einstechen und weiter. Sechsmal – genau einmal rundherum!")
        for k in range(1, 6):
            self.play(Create(bogen(k)), run_time=0.5)
            self.play(FadeIn(punkt(P[(k + 1) % 6], VIOLETT, 0.09)), run_time=0.25)
        self.pause(1.5)

        # 4
        sechs = Polygon(*P, color=BLAU, stroke_width=5, fill_color=BLAU, fill_opacity=0.2)
        self.schritt("Schritt 3: Die 6 Punkte verbinden. Fertig ist das regelmässige Sechseck.")
        self.play(Create(sechs))
        self.play(*[Create(Line(M, p, color=GRAU, stroke_width=2)) for p in P])
        self.pause(2.0)

        # 5
        u6 = formel(r"\text{Sechseck: } 6 \cdot r = 3 \cdot d", 42, color=BLAU).move_to(V(X, 1.4))
        self.schritt("Jede Seite ist so lang wie r. Umfang vom Sechseck: 6 · r. Das sind 3 Durchmesser.")
        self.play(Write(u6))
        self.pause(2.5)

        # 6
        uk = formel(r"\text{Kreis: } \pi \cdot d", 42).move_to(V(X, 0.2))
        pi = formel(r"\pi > 3", 54, color=GOLD).move_to(V(X, -1.1))
        self.schritt("Der Kreis ist aussen herum etwas länger als das Sechseck. Darum ist Pi etwas mehr als 3.")
        self.play(Indicate(kreis, color=ROT))
        self.play(Write(uk))
        self.play(Write(pi))
        self.merksatz(pi)
        self.pause(3.5)
