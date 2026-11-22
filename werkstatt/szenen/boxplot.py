from matheo_stil import *

META = {
    "id": "boxplot",
    "titel": "Einen Boxplot zeichnen – und der gleitende Durchschnitt",
    "lernziele": ["M2K7-7b-3"],
    "uebungen": ["m2-7b-quartil", "m2-7b-median", "m2-7b-gleitend"],
    "kernidee": "Für einen Boxplot ordnet man die Daten und sucht fünf Werte: Minimum, unteres Quartil, Median, "
                "oberes Quartil, Maximum. Die Box enthält die mittlere Hälfte der Daten. Beim gleitenden Durchschnitt "
                "mittelt man immer einige aufeinanderfolgende Werte und rückt dann eins weiter.",
    "merksatz": "Boxplot: Min – Q1 – Median – Q3 – Max. In der Box liegt die mittlere Hälfte.",
}

D = [2, 3, 4, 4, 5, 6, 7, 7, 8, 9, 10]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Boxplot")
        zahlen = VGroup(*[Text(str(d), font_size=34) for d in D]).arrange(RIGHT, buff=0.42).move_to(V(0, 2.0))

        # 1
        self.schritt("11 Kinder notieren ihre Lesezeit in Stunden, schon geordnet.")
        self.play(FadeIn(zahlen))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Der Median ist der Wert in der Mitte: 6.")
        self.play(zahlen[5].animate.set_color(ROT).scale(1.3))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Mitte der unteren Hälfte: Q1 = 4. Mitte der oberen: Q3 = 8.")
        self.play(zahlen[2].animate.set_color(BLAU).scale(1.3), zahlen[8].animate.set_color(BLAU).scale(1.3))
        self.play(zahlen[0].animate.set_color(GRUEN), zahlen[10].animate.set_color(GRUEN))
        self.pause(2.0)

        # 4
        nl = NumberLine(x_range=[0, 12, 1], length=10, color=TINTE, include_numbers=False).move_to(V(0, -0.6))
        zl = VGroup(*[formel(str(i), 24).next_to(nl.n2p(i), DOWN, 0.15) for i in range(0, 13, 2)])
        y = 0.3
        box = Rectangle(width=nl.n2p(8)[0] - nl.n2p(4)[0], height=0.8, color=BLAU, stroke_width=4, fill_color=BLAU, fill_opacity=0.25)
        box.move_to(V((nl.n2p(4)[0] + nl.n2p(8)[0]) / 2, y))
        med = Line(V(nl.n2p(6)[0], y - 0.4), V(nl.n2p(6)[0], y + 0.4), color=ROT, stroke_width=6)
        w1 = Line(V(nl.n2p(2)[0], y), V(nl.n2p(4)[0], y), color=GRUEN, stroke_width=4)
        w2 = Line(V(nl.n2p(8)[0], y), V(nl.n2p(10)[0], y), color=GRUEN, stroke_width=4)
        e1 = Line(V(nl.n2p(2)[0], y - 0.25), V(nl.n2p(2)[0], y + 0.25), color=GRUEN, stroke_width=4)
        e2 = Line(V(nl.n2p(10)[0], y - 0.25), V(nl.n2p(10)[0], y + 0.25), color=GRUEN, stroke_width=4)
        self.schritt("Schritt 3: Box von 4 bis 8, Strich beim Median, Antennen bis 2 und 10.")
        self.play(Create(nl), FadeIn(zl))
        self.play(Create(box), Create(med))
        self.play(Create(w1), Create(w2), Create(e1), Create(e2))
        self.pause(2.0)

        # 5
        self.schritt("In der Box liegt die mittlere Hälfte der Kinder: zwischen 4 und 8 Stunden.")
        self.play(Indicate(box, color=BLAU))
        self.pause(1.5)

        # 6
        self.schritt("Gleitender Durchschnitt: 3 Werte mitteln, dann eins weiterrücken.")
        rahmen = SurroundingRectangle(zahlen[0:3], color=VIOLETT, buff=0.12)
        mw = ["3", "3,7", "4,3"]
        alt = None
        for i in range(3):
            t = Text("Ø " + mw[i], font_size=26, color=VIOLETT).next_to(zahlen[i + 1], UP, 0.3)
            if i == 0:
                self.play(Create(rahmen), FadeIn(t))
            else:
                self.play(rahmen.animate.move_to(zahlen[i:i + 3]), FadeOut(alt), FadeIn(t))
            alt = t
            self.pause(0.6)
        self.pause(1.5)

        # 7
        m = Text("Min – Q1 – Median – Q3 – Max", font_size=30).move_to(V(0, -1.9))
        self.schritt("Merke: Ein Boxplot zeigt fünf Werte. Die Box enthält die mittlere Hälfte.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
