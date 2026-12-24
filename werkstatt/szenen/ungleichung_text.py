from matheo_stil import *

META = {
    "id": "ungleichung-sachverhalt",
    "titel": "Sachverhalte als Ungleichung: höchstens, mindestens",
    "lernziele": ["M3K7-7a-4"],
    "uebungen": ["m3-7a-ungl"],
    "kernidee": "«Höchstens» heisst ≤, «mindestens» heisst ≥, «weniger als» heisst <, «mehr als» heisst >. "
                "Man notiert den Sachverhalt als Ungleichung, löst sie wie eine Gleichung und prüft, welche Zahlen passen.",
    "merksatz": "höchstens ≤ · mindestens ≥ · weniger als < · mehr als >",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ungleichungen aus Texten")
        X = 3.3

        # 1
        self.schritt("Mia hat 50 Fr. Ein Kinoticket kostet 12 Fr. Wie viele Tickets kann sie höchstens kaufen?")
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: x Tickets kosten 12 · x. Das darf höchstens 50 sein: ≤.")
        f1 = formel(r"12 \cdot x \le 50", 54, color=BLAU).move_to(V(-2.8, 1.9))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Wie eine Gleichung lösen: durch 12 teilen. x ≤ 4.16…")
        f2 = formel(r"x \le 4.16\ldots", 50).move_to(V(-2.8, 0.9))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Nur ganze Tickets: 0, 1, 2, 3 oder 4. Höchstens 4 Tickets.")
        nl = NumberLine(x_range=[0, 6, 1], length=5, color=TINTE, include_numbers=False).move_to(V(-2.8, -0.4))
        zl = VGroup(*[formel(str(i), 26).next_to(nl.n2p(i), DOWN, 0.15) for i in range(7)])
        self.play(Create(nl), FadeIn(zl))
        self.play(LaggedStart(*[FadeIn(punkt(nl.n2p(i), GRUEN, 0.11)) for i in range(5)], lag_ratio=0.2))
        self.pause(1.5)

        # 5
        self.schritt("Die vier Zeichen: höchstens, mindestens, weniger als, mehr als.")
        t = VGroup(*[formel(z, 36) for z in [r"\text{höchstens} \;\le", r"\text{mindestens} \;\ge",
                                              r"\text{weniger als} \;<", r"\text{mehr als} \;>"]]).arrange(DOWN, buff=0.25, aligned_edge=RIGHT).move_to(V(X, 1.4))
        self.play(LaggedStart(*[FadeIn(z) for z in t], lag_ratio=0.3))
        self.pause(2.0)

        # 6
        self.schritt("Merke: Das Wort im Text bestimmt das Zeichen der Ungleichung.")
        self.merksatz(t, GRUEN)
        self.pause(3.5)
