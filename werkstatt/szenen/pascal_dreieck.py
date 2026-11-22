from matheo_stil import *

META = {
    "id": "pascalsches-dreieck",
    "titel": "Das pascalsche Dreieck – jede Zahl aus zwei Zahlen",
    "lernziele": ["M3K9-9b-4"],
    "uebungen": ["m3-9b-binom"],
    "kernidee": "Jede Zeile beginnt und endet mit 1. Jede andere Zahl ist die Summe der zwei Zahlen schräg darüber. "
                "So entsteht Zeile für Zeile das pascalsche Dreieck.",
    "merksatz": "Rand: immer 1. Innen: Summe der zwei Zahlen schräg darüber.",
}

from math import comb
GOLD = "#C2850C"
DX, DY = 0.95, 0.72
Y0 = 2.35
CX = -1.8


def pos(n, k):
    return V(CX + (k - n / 2) * DX, Y0 - n * DY)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Das pascalsche Dreieck")
        zahl = {}

        def z(n, k, farbe=TINTE):
            m = formel(str(comb(n, k)), 40, color=farbe).move_to(pos(n, k))
            zahl[(n, k)] = m
            return m

        # 1
        self.schritt("Oben steht eine 1. Jede Zeile beginnt und endet mit 1.")
        self.play(Write(z(0, 0)))
        self.play(Write(z(1, 0)), Write(z(1, 1)))
        self.play(Write(z(2, 0)), Write(z(2, 2)))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Jede Zahl innen ist die Summe der zwei Zahlen schräg darüber: 1 + 1 = 2.")
        kr = VGroup(Circle(0.3, color=BLAU, stroke_width=4).move_to(pos(1, 0)), Circle(0.3, color=BLAU, stroke_width=4).move_to(pos(1, 1)))
        self.play(Create(kr))
        self.play(TransformFromCopy(VGroup(zahl[(1, 0)], zahl[(1, 1)]), z(2, 1, ROT)))
        rech = formel(r"1 + 1 = 2", 40, color=ROT).move_to(V(4.0, 1.6))
        self.play(Write(rech))
        self.play(FadeOut(kr))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Nächste Zeile. Rand 1, innen 1 + 2 = 3 und 2 + 1 = 3.")
        self.play(Write(z(3, 0)), Write(z(3, 3)))
        for k in (1, 2):
            self.play(TransformFromCopy(VGroup(zahl[(2, k - 1)], zahl[(2, k)]), z(3, k, ROT)), run_time=0.8)
        self.play(Transform(rech, formel(r"1 + 2 = 3", 40, color=ROT).move_to(V(4.0, 1.6))))
        self.pause(2.0)

        # 4
        self.schritt("Und so weiter: 1 + 3 = 4, 3 + 3 = 6. Zeile für Zeile.")
        for n in (4, 5, 6):
            self.play(Write(z(n, 0)), Write(z(n, n)), run_time=0.5)
            for k in range(1, n):
                self.play(TransformFromCopy(VGroup(zahl[(n - 1, k - 1)], zahl[(n - 1, k)]), z(n, k, ROT)), run_time=0.45)
            if n == 4:
                self.play(Transform(rech, formel(r"3 + 3 = 6", 40, color=ROT).move_to(V(4.0, 1.6))))
        self.pause(2.0)

        # 5
        self.schritt("Das Dreieck ist symmetrisch: Links und rechts stehen die gleichen Zahlen.")
        for a, b in (((6, 1), (6, 5)), ((6, 2), (6, 4)), ((5, 2), (5, 3))):
            bog = ArcBetweenPoints(pos(*a) + V(0, -0.3), pos(*b) + V(0, -0.3), angle=PI / 3, color=GOLD, stroke_width=4)
            self.play(zahl[a].animate.set_color(GOLD), zahl[b].animate.set_color(GOLD), Create(bog), run_time=0.8)
        self.pause(2.5)

        # 6
        regel = VGroup(Text("Rand: immer 1", font_size=30), Text("Innen: Summe der", font_size=30),
                       Text("zwei Zahlen darüber", font_size=30)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(V(4.6, -0.2))
        self.schritt("Merke: Am Rand steht immer 1. Innen addierst du die zwei Zahlen schräg darüber.")
        self.play(FadeOut(rech), FadeIn(regel))
        self.merksatz(regel)
        self.pause(3.5)
