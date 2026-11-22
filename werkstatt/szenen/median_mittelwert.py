from matheo_stil import *

META = {
    "id": "median-mittelwert",
    "titel": "Median, Spannweite und Mittelwert",
    "lernziele": ["M2K7-7b-1", "M2K7-7b-2"],
    "uebungen": ["m2-7b-median", "m2-7b-mean", "m2-7b-range", "3a-mean", "3a-median"],
    "kernidee": "Median: Werte ordnen und den mittleren nehmen. Spannweite: grösster minus kleinster Wert. "
                "Mittelwert: alles zusammenzählen und gerecht verteilen (durch die Anzahl teilen).",
    "merksatz": "Median = Wert in der Mitte der geordneten Liste. Mittelwert = Summe : Anzahl. Spannweite = Max − Min.",
}

Q = 0.38                     # Kästchengrösse
BASIS = -2.05
WERTE = [3, 7, 2, 4, 9]
xs = lambda i: -5.4 + 1.05 * i


def saeule(n, i, farbe=BLAU):
    return VGroup(*[Square(Q, color=TINTE, stroke_width=2, fill_color=farbe, fill_opacity=0.7)
                    .move_to(V(xs(i), BASIS + Q / 2 + k * Q)) for k in range(n)])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Was ist ein typischer Wert?")
        X = 2.9
        boden = Line(V(-6.0, BASIS), V(-0.6, BASIS), stroke_width=3)
        s = [saeule(n, i) for i, n in enumerate(WERTE)]
        z = [formel(str(n), 34).move_to(V(xs(i), BASIS - 0.32)) for i, n in enumerate(WERTE)]

        # 1
        self.schritt("5 Kinder zählen ihre Murmeln: 3, 7, 2, 4 und 9. Was ist ein typischer Wert?")
        self.play(Create(boden))
        self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.3) for g in s], lag_ratio=0.2), *[FadeIn(t) for t in z], run_time=1.6)
        self.pause(2.5)

        # 2 – ordnen
        ordnung = sorted(range(5), key=lambda i: WERTE[i])
        self.schritt("Für den Median zuerst der Grösse nach ordnen: 2, 3, 4, 7, 9.")
        self.play(*[s[i].animate.move_to(V(xs(neu), s[i].get_center()[1])) for neu, i in enumerate(ordnung)],
                  *[z[i].animate.move_to(V(xs(neu), BASIS - 0.32)) for neu, i in enumerate(ordnung)], run_time=1.5)
        s = [s[i] for i in ordnung]; z = [z[i] for i in ordnung]
        self.pause(2.0)

        # 3 – Median
        m = formel(r"\text{Median} = 4", 46, color=ROT).move_to(V(X, 2.1))
        self.schritt("Der Wert genau in der Mitte heisst Median. Hier ist das 4.")
        self.play(Indicate(s[2], color=ROT), z[2].animate.set_color(ROT))
        self.play(TransformFromCopy(z[2], m))
        self.pause(2.5)

        # 4 – Spannweite
        sp = formel(r"\text{Spannweite} = 9 - 2 = 7", 40, color=VIOLETT).move_to(V(X, 1.1))
        self.schritt("Spannweite: grösster Wert minus kleinster Wert. 9 − 2 = 7.")
        self.play(z[4].animate.set_color(VIOLETT), z[0].animate.set_color(VIOLETT))
        self.play(Write(sp))
        self.pause(2.5)

        # 5 – Summe
        su = formel(r"2 + 3 + 4 + 7 + 9 = 25", 40).move_to(V(X, 0.0))
        self.schritt("Für den Mittelwert alle Murmeln zusammenzählen: 25 Murmeln.")
        self.play(Write(su))
        self.pause(2.0)

        # 6 – gerecht verteilen
        mw = formel(r"\text{Mittelwert} = 25 : 5 = 5", 44, color=GRUEN).move_to(V(X, -1.1))
        self.schritt("Dann gerecht verteilen: 25 : 5 = 5. Jedes Kind hätte 5 Murmeln.")
        zuviel = [(i, k) for i in range(5) for k in range(5, len(s[i]))]
        luecken = [(i, k) for i in range(5) for k in range(len(s[i]), 5)]
        bewegungen = []
        for (i, k), (j, l) in zip(zuviel, luecken):
            bewegungen.append(s[i][k].animate.move_to(V(xs(j), BASIS + Q / 2 + l * Q)).set_fill(GRUEN, 0.7))
        linie = DashedLine(V(-6.0, BASIS + 5 * Q), V(-0.6, BASIS + 5 * Q), color=GRUEN, stroke_width=4)
        self.play(LaggedStart(*bewegungen, lag_ratio=0.25), run_time=2.5)
        self.play(Create(linie), Write(mw))
        self.pause(2.5)

        # 7
        self.schritt("Median: die Mitte. Mittelwert: alles gerecht verteilt. Beide zeigen einen typischen Wert.")
        self.merksatz(VGroup(m, mw))
        self.pause(3.5)
