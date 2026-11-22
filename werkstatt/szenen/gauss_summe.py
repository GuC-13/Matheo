from matheo_stil import *

META = {
    "id": "gauss-summe-kredit",
    "titel": "Die Gauss-Summe 1 + 2 + … + n und Kreditzinsen",
    "lernziele": ["M3K4-4b-1"],
    "uebungen": ["m3-4b-gauss", "m3-4b-1"],
    "kernidee": "Schreibt man 1 + 2 + … + n zweimal, einmal rückwärts, ergibt jedes Paar n + 1. Darum ist die Summe "
                "n · (n + 1) : 2. Bei einem Kredit, der in gleichen Raten abbezahlt wird, sinkt der Zins jeden Monat gleich – "
                "die Zinskosten sind eine solche Summe.",
    "merksatz": "1 + 2 + … + n = n · (n + 1) : 2",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Gauss-Summe")
        X = 3.3

        # 1
        self.schritt("Wie gross ist 1 + 2 + 3 + … + 100? Zusammenzählen dauert lange.")
        f0 = formel(r"1 + 2 + 3 + \dots + 99 + 100", 44).move_to(V(-2.4, 2.1))
        self.play(Write(f0))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Die Summe nochmals rückwärts darunterschreiben.")
        f1 = formel(r"100 + 99 + 98 + \dots + 2 + 1", 44, color=BLAU).move_to(V(-2.4, 1.3))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Jedes Paar übereinander gibt 101. Es sind 100 Paare.")
        f2 = formel(r"101 + 101 + 101 + \dots + 101", 44, color=GRUEN).move_to(V(-2.4, 0.4))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: 100 mal 101 ist die doppelte Summe. Also durch 2: 5050.")
        f3 = formel(r"100 \cdot 101 : 2 = 5050", 48, color=GRUEN).move_to(V(-2.4, -0.6))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        self.schritt("Kredit: 12 000 Fr. in 12 Raten, 1 % Zins pro Monat auf die Restschuld: 120 + 110 + … + 10.")
        f4 = formel(r"10 \cdot (1 + 2 + \dots + 12) = 10 \cdot 78 = 780 \text{ Fr.}", 38, color=VIOLETT).move_to(V(-1.4, -1.6))
        self.play(Write(f4))
        self.pause(2.5)

        # 6
        m = formel(r"1 + 2 + \dots + n = \frac{n\,(n+1)}{2}", 40).move_to(V(X, 1.4))
        self.schritt("Merke: Die Summe von 1 bis n ist n mal (n + 1) durch 2.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
