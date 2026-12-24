from matheo_stil import *

META = {
    "id": "autokosten-km",
    "titel": "Was kostet ein Auto pro Kilometer?",
    "lernziele": ["M3K4-4b-4"],
    "uebungen": ["m3-4b-autokosten"],
    "kernidee": "Ein Auto hat feste Kosten (Versicherung, Steuer, Wertverlust) und Kosten pro km (Benzin, Service). "
                "Gesamtkosten = feste Kosten + km · Kosten pro km. Durch die gefahrenen km geteilt gibt das die Kilometerkosten. "
                "Wer mehr fährt, zahlt pro km weniger.",
    "merksatz": "Kilometerkosten = (feste Kosten + km · Kosten pro km) : km",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Kosten pro Kilometer")
        X = 3.3

        # 1
        self.schritt("Ein Auto kostet pro Jahr 6000 Fr. fest und dazu 20 Rappen pro km.")
        f0 = formel(r"6000 \text{ Fr.} + 0.20 \text{ Fr. pro km}", 42).move_to(V(-2.4, 2.1))
        self.play(Write(f0))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Familie A fährt 15 000 km. Gesamtkosten: 6000 + 3000 = 9000 Fr.")
        a1 = formel(r"6000 + 15\,000 \cdot 0.20 = 9000 \text{ Fr.}", 40, color=BLAU).move_to(V(-2.4, 1.1))
        self.play(Write(a1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Durch die km teilen: 9000 : 15 000 = 0.60 Fr. pro km.")
        a2 = formel(r"9000 : 15\,000 = 0.60 \text{ Fr./km}", 40, color=BLAU).move_to(V(-2.4, 0.3))
        self.play(Write(a2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Familie B fährt nur 10 000 km: 8000 Fr., also 0.80 Fr. pro km.")
        b1 = formel(r"8000 : 10\,000 = 0.80 \text{ Fr./km}", 40, color=ROT).move_to(V(-2.4, -0.7))
        self.play(Write(b1))
        self.pause(2.0)

        # 5
        self.schritt("Wer weniger fährt, zahlt pro km mehr, weil die festen Kosten gleich bleiben.")
        self.play(Indicate(b1, color=ROT))
        self.pause(1.5)

        # 6
        m = Text("(feste Kosten\n+ km · Kosten pro km)\n: Anzahl km", font_size=28).move_to(V(X + 0.4, -0.4))
        self.schritt("Merke: Alle Kosten zusammenzählen und durch die km teilen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
