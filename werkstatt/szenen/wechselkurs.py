from matheo_stil import *

META = {
    "id": "wechselkurs",
    "titel": "Geld wechseln – Ankaufs- und Verkaufskurs",
    "lernziele": ["M2K5-5b-1", "M2K5-5b-2"],
    "uebungen": ["m2-5b-kurs", "m2-5b-1"],
    "kernidee": "Der Kurs sagt, wie viele Franken 1 Euro kostet. Kaufst du Euro, gilt der höhere Verkaufskurs der "
                "Bank. Bringst du Euro zurück, gilt der tiefere Ankaufskurs. Franken → Euro: durch den Kurs teilen.",
    "merksatz": "€ → Fr.: mal Kurs. Fr. → €: durch Kurs. Die Bank verkauft teurer, als sie ankauft.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Geld wechseln")
        X = 3.2
        tafel = VGroup(Text("Bank", font_size=30, weight=BOLD),
                       Text("Verkauf: 1 € = 0,97 Fr.", font_size=28, color=ROT),
                       Text("Ankauf:  1 € = 0,92 Fr.", font_size=28, color=GRUEN)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(V(-3.6, 1.7))
        rahmen = SurroundingRectangle(tafel, color=GRAU, buff=0.25, corner_radius=0.1)

        # 1
        self.schritt("Die Bank zeigt zwei Kurse für den Euro: einen zum Verkaufen und einen zum Ankaufen.")
        self.play(FadeIn(tafel), Create(rahmen))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Vor den Ferien kaufst du 200 €. Die Bank verkauft dir die Euro: 200 · 0,97 = 194 Fr.")
        f1 = formel(r"200 \cdot 0{,}97 = 194 \text{ Fr.}", 44, color=ROT).move_to(V(X, 1.9))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Nach den Ferien bringst du 50 € zurück. Jetzt kauft die Bank an: 50 · 0,92 = 46 Fr.")
        f2 = formel(r"50 \cdot 0{,}92 = 46 \text{ Fr.}", 44, color=GRUEN).move_to(V(X, 0.9))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Wie viele Euro bekommst du für 97 Fr.? Umgekehrt rechnen: durch den Kurs teilen.")
        f3 = formel(r"97 : 0{,}97 = 100 \text{ €}", 44, color=BLAU).move_to(V(X, -0.1))
        f3 = formel(r"97 : 0{,}97 = 100 \text{ Euro}", 44, color=BLAU).move_to(V(X, -0.1))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        t = Text("Die Bank verkauft teurer,\nals sie ankauft.", font_size=26).move_to(V(-3.6, -0.4))
        self.schritt("Die Bank verkauft teurer, als sie ankauft. Der Unterschied ist ihr Gewinn.")
        self.play(FadeIn(t))
        self.pause(2.0)

        # 6
        m = Text("€ → Fr.: mal Kurs\nFr. → €: durch Kurs", font_size=30).move_to(V(0, -1.9))
        self.schritt("Merke: Von Euro in Franken mal den Kurs, von Franken in Euro durch den Kurs.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
