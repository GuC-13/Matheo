from matheo_stil import *

META = {
    "id": "proportional-graph",
    "titel": "Proportional – eine Gerade durch den Nullpunkt",
    "lernziele": ["M2K3-3c-3"],
    "uebungen": ["m2-3a-1", "m2-3b-1"],
    "kernidee": "Die Wertepaare einer proportionalen Zuordnung liegen im Koordinatensystem auf einer Geraden durch den Nullpunkt. "
                "Zwischenwerte kann man am Graphen ablesen.",
    "merksatz": "Proportional: Die Punkte liegen auf einer Geraden durch den Nullpunkt (0 | 0).",
}

O = V(-5.6, -2.2)
EX, EY = 1.1, 0.38          # 1 kg, 1 Fr.
GOLD = "#C2850C"


def P(kg, fr):
    return O + V(kg * EX, fr * EY)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Proportional im Koordinatensystem")
        X = 3.3
        gitter = VGroup(*[Line(P(i, 0), P(i, 12), color="#DDD5C4", stroke_width=1.5) for i in range(1, 5)],
                        *[Line(P(0, j), P(4.4, j), color="#DDD5C4", stroke_width=1.5) for j in range(3, 13, 3)])
        ax = VGroup(Arrow(P(0, 0), P(4.6, 0), buff=0, stroke_width=3, color=TINTE, tip_length=0.2),
                    Arrow(P(0, 0), P(0, 12.8), buff=0, stroke_width=3, color=TINTE, tip_length=0.2))
        zx = VGroup(*[formel(str(i), 26).move_to(P(i, 0) + V(0, -0.28)) for i in range(5)])
        zy = VGroup(*[formel(str(j), 26).move_to(P(0, j) + V(-0.3, 0)) for j in range(3, 13, 3)])
        tx = Text("kg", font_size=22).move_to(P(4.6, 0) + V(0, 0.3))
        ty = Text("Fr.", font_size=22).move_to(P(0, 12.8) + V(0.4, 0))

        # 1
        self.schritt("1 kg Äpfel kostet 3 Fr. Wir zeichnen das in ein Koordinatensystem.")
        self.play(FadeIn(gitter), Create(ax), Write(zx), Write(zy), FadeIn(tx), FadeIn(ty))
        self.pause(2.0)

        # 2 – Tabelle
        werte = [(1, 3), (2, 6), (3, 9)]
        kopf = VGroup(Text("kg", font_size=26, color=BLAU), Text("Fr.", font_size=26, color=BLAU)).arrange(RIGHT, buff=1.2).move_to(V(X, 2.2))
        zeilen = VGroup(*[VGroup(formel(str(k), 36), formel(str(f), 36)).arrange(RIGHT, buff=1.4).move_to(V(X, 1.6 - 0.6 * i))
                          for i, (k, f) in enumerate(werte)])
        self.schritt("Schritt 1: Wertepaare in eine Tabelle: 1 kg → 3 Fr., 2 kg → 6 Fr., 3 kg → 9 Fr.")
        self.play(FadeIn(kopf))
        self.play(LaggedStart(*[FadeIn(z) for z in zeilen], lag_ratio=0.3))
        self.pause(2.0)

        # 3 – Punkte
        self.schritt("Schritt 2: Jedes Paar ist ein Punkt: nach rechts die kg, nach oben die Franken.")
        pkte = VGroup()
        for i, (k, f) in enumerate(werte):
            h = DashedLine(P(k, 0), P(k, f), color=GRAU, stroke_width=2)
            self.play(Indicate(zeilen[i]), Create(h), run_time=0.7)
            d = punkt(P(k, f), ROT, 0.1)
            self.play(FadeIn(d), FadeOut(h), run_time=0.4)
            pkte.add(d)
        self.pause(1.5)

        # 4 – Gerade
        g = Line(P(0, 0), P(4.1, 12.3), color=ROT, stroke_width=5)
        self.schritt("Schritt 3: Die Punkte liegen auf einer Geraden. Sie geht durch 0, denn 0 kg kosten 0 Fr.")
        self.play(FadeIn(punkt(P(0, 0), ROT, 0.1)))
        self.play(Create(g))
        self.pause(2.5)

        # 5 – ablesen
        hoch = DashedLine(P(2.5, 0), P(2.5, 7.5), color=BLAU, stroke_width=4)
        links = DashedLine(P(2.5, 7.5), P(0, 7.5), color=BLAU, stroke_width=4)
        ab = formel(r"2.5\ \text{kg} \to 7.50\ \text{Fr.}", 40, color=GOLD).move_to(V(X, -0.6))
        self.schritt("Ablesen: 2.5 kg? Hinauf bis zur Geraden, dann nach links: 7.50 Fr.")
        self.play(Create(hoch))
        self.play(Create(links))
        self.play(Write(ab))
        self.pause(2.5)

        # 6
        m = Text("Gerade durch (0 | 0)", font_size=32, color=ROT).move_to(V(X, -1.7))
        self.schritt("Merke: Proportional heisst: eine Gerade, die durch den Nullpunkt geht.")
        self.play(FadeIn(m))
        self.merksatz(m, ROT)
        self.pause(3.5)
