from matheo_stil import *

META = {
    "id": "auswahl-ohne-reihenfolge",
    "titel": "Auswählen ohne Reihenfolge – 5 über 2",
    "lernziele": ["M3K9-9b-2"],
    "uebungen": ["m3-9b-binom", "m2-7a-1"],
    "kernidee": "Wählt man 2 aus 5 aus und die Reihenfolge spielt keine Rolle, zählt man zuerst mit Reihenfolge (5 · 4) "
                "und teilt dann durch die Anzahl Reihenfolgen jedes Paars (2). Das ist der Binomialkoeffizient «5 über 2».",
    "merksatz": "5 über 2 = 5 · 4 : (2 · 1) = 10",
}

GOLD = "#C2850C"
L = "ABCDE"
X0, Y0, SX, SY = -6.0, 1.9, 1.15, 0.62


class Clip(MatheoSzene):
    def construct(self):
        self.titel("2 aus 5 auswählen")
        X = 3.6
        kinder = VGroup(*[VGroup(Circle(0.32, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.4),
                                 Text(c, font_size=28)).move_to(V(-5.2 + 1.1 * i, 0.4)) for i, c in enumerate(L)])

        # 1
        self.schritt("Aus 5 Kindern A, B, C, D, E werden 2 gewählt. Wie viele Möglichkeiten gibt es?")
        self.play(LaggedStart(*[FadeIn(k) for k in kinder], lag_ratio=0.15))
        self.pause(2.5)

        # 2
        paare = VGroup()
        for i, a in enumerate(L):
            j = 0
            for b in L:
                if a == b:
                    continue
                paare.add(Text(a + b, font_size=28).move_to(V(X0 + 0.4 + j * SX, Y0 - i * SY)))
                j += 1
        f1 = formel(r"5 \cdot 4 = 20", 44).move_to(V(X, 2.0))
        self.schritt("Schritt 1: Für das erste Kind gibt es 5 Möglichkeiten, für das zweite noch 4: 5 · 4 = 20.")
        self.play(FadeOut(kinder))
        self.play(LaggedStart(*[FadeIn(p) for p in paare], lag_ratio=0.05), run_time=2.0)
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        doppelt = [p for p in paare if p.text[1] < p.text[0]]
        self.schritt("Aber AB und BA sind dieselben 2 Kinder! Jedes Paar ist doppelt gezählt.")
        ab = [p for p in paare if p.text in ("AB", "BA")]
        self.play(*[p.animate.set_color(ROT) for p in ab])
        self.play(*[p.animate.set_opacity(0.25) for p in doppelt])
        self.pause(2.5)

        # 4
        f2 = formel(r"20 : 2 = 10", 44, color=GOLD).move_to(V(X, 0.9))
        self.schritt("Schritt 2: Darum durch 2 teilen: 20 : 2 = 10 verschiedene Paare.")
        self.play(*[p.animate.set_color(GRUEN) for p in paare if p.text[1] > p.text[0]])
        self.play(Write(f2))
        self.pause(2.5)

        # 5
        f3 = formel(r"\binom{5}{2} = \frac{5 \cdot 4}{2 \cdot 1} = 10", 46).move_to(V(X, -0.6))
        self.schritt("Man schreibt das so und sagt «5 über 2». Der Taschenrechner kennt es als nCr.")
        self.play(Write(f3))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Zuerst mit Reihenfolge zählen, dann durch die Anzahl Reihenfolgen teilen.")
        self.merksatz(f3)
        self.pause(3.5)
