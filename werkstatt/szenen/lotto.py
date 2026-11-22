from matheo_stil import *

META = {
    "id": "lotto-binomialkoeffizient",
    "titel": "Lotto-Chancen mit dem Binomialkoeffizienten",
    "lernziele": ["M3K9-9b-3"],
    "uebungen": ["m3-9b-binom", "m3-9b-1"],
    "kernidee": "Wählt man k aus n Dingen ohne Reihenfolge, gibt es (n über k) Möglichkeiten: zuerst mit Reihenfolge "
                "zählen, dann durch die Anzahl Anordnungen k! teilen. Bei 6 aus 42 sind das 5 245 786 Tipps – "
                "die Chance auf 6 Richtige ist 1 : 5 245 786.",
    "merksatz": "Ohne Reihenfolge: mit Reihenfolge zählen, dann durch k! teilen.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Lotto und Binomialkoeffizient")
        X = 3.3

        # 1
        self.schritt("Klein anfangen: 2 Kugeln aus 5 ziehen. Wie viele Möglichkeiten gibt es?")
        k = VGroup(*[VGroup(Circle(0.3, color=BLAU, fill_opacity=0.3), Text(str(i), font_size=26)) for i in range(1, 6)]
                   ).arrange(RIGHT, buff=0.25).move_to(V(-3.4, 2.1))
        self.play(FadeIn(k))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Mit Reihenfolge: 5 für die erste, 4 für die zweite: 5 · 4 = 20.")
        f1 = formel(r"5 \cdot 4 = 20", 44, color=BLAU).move_to(V(-3.4, 1.0))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Beim Lotto zählt die Reihenfolge nicht: 1-3 ist gleich wie 3-1. Durch 2 teilen.")
        f2 = formel(r"20 : 2 = 10 = \binom{5}{2}", 44, color=GRUEN).move_to(V(-3.4, 0.0))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Lotto 6 aus 42: oben 42 · 41 · … · 37, unten 6 · 5 · … · 1.")
        f3 = MathTex(r"\binom{42}{6} = \frac{42\cdot41\cdot40\cdot39\cdot38\cdot37}{6\cdot5\cdot4\cdot3\cdot2\cdot1}", font_size=40,
                     color=VIOLETT).move_to(V(-1.5, -1.2))
        self.play(Write(f3))
        f4 = formel(r"= 5\,245\,786", 44, color=VIOLETT).next_to(f3, DOWN, 0.25)
        self.play(Write(f4))
        self.pause(2.0)

        # 5
        self.schritt("Die Chance auf 6 Richtige ist also 1 zu 5 245 786 – fast null.")
        p = formel(r"P = \frac{1}{5\,245\,786}", 40, color=ROT).move_to(V(X + 0.6, 1.9))
        self.play(Write(p))
        self.pause(2.0)

        # 6
        m = Text("ohne Reihenfolge:\nmit Reihenfolge zählen,\ndann durch k! teilen", font_size=26).move_to(V(X + 0.6, 0.4))
        self.schritt("Merke: Ohne Reihenfolge zuerst mit Reihenfolge zählen, dann durch k! teilen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
