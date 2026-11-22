from matheo_stil import *

META = {
    "id": "teiler-systematisch",
    "titel": "Alle Teiler finden – mit Teilerpaaren",
    "lernziele": ["M1K2-2c-1"],
    "uebungen": ["2c-teiler", "2c-teilbar"],
    "kernidee": "Teiler kommen in Paaren: 24 = 1 · 24 = 2 · 12 = 3 · 8 = 4 · 6. Man prüft der Reihe nach 1, 2, 3, … "
                "und hört auf, wenn sich die Paare wiederholen.",
    "merksatz": "Der Reihe nach prüfen, Teiler paarweise notieren, aufhören, wenn sich die Paare wiederholen.",
}

GOLD = "#C2850C"
Q = 0.24


def feld(r, c, x, y, farbe):
    return VGroup(*[Square(Q, color=TINTE, stroke_width=1.5, fill_color=farbe, fill_opacity=0.6)
                    .move_to(V(x + Q / 2 + j * Q, y - Q / 2 - i * Q)) for i in range(r) for j in range(c)])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Alle Teiler von 24")
        XL = 3.0
        zeilen = [r"24 = 1 \cdot 24", r"24 = 2 \cdot 12", r"24 = 3 \cdot 8", r"24 = 4 \cdot 6"]
        z = [formel(t, 40).move_to(V(XL, 2.1 - 0.62 * i)) for i, t in enumerate(zeilen)]
        bilder = [feld(1, 24, -6.6, 2.4, BLAU), feld(2, 12, -6.6, 1.9, GRUEN), feld(3, 8, -6.6, 1.15, VIOLETT), feld(4, 6, -4.4, 1.15, ROT)]

        # 1
        self.schritt("24 Plättchen. Auf wie viele Arten kann man sie in ein Rechteck legen?")
        self.play(FadeIn(bilder[0]))
        self.play(Write(z[0]))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Der Reihe nach prüfen. 2 geht: 2 Reihen mit 12. Also sind 2 und 12 Teiler.")
        self.play(FadeIn(bilder[1]))
        self.play(Write(z[1]))
        self.pause(2.5)

        # 3
        self.schritt("3 geht auch: 3 Reihen mit 8. Und 4 geht: 4 Reihen mit 6.")
        self.play(FadeIn(bilder[2]), Write(z[2]))
        self.play(FadeIn(bilder[3]), Write(z[3]))
        self.pause(2.5)

        # 4
        f5 = formel(r"5\ \text{geht nicht}", 40, color=ROT).move_to(V(XL, 2.1 - 0.62 * 4))
        f6 = formel(r"6 \cdot 4\ \text{kennen wir schon!}", 40, color=ROT).move_to(V(XL, 2.1 - 0.62 * 5))
        self.schritt("5 geht nicht. Bei 6 kommt 6 · 4 – dieses Paar haben wir schon. Jetzt aufhören!")
        self.play(Write(f5))
        self.play(Write(f6))
        self.pause(2.5)

        # 5
        t = formel(r"T(24) = \{1, 2, 3, 4, 6, 8, 12, 24\}", 46, color=GOLD).move_to(V(-0.5, -2.2))
        self.schritt("Schritt 2: Alle Zahlen aus den Paaren aufschreiben. 24 hat 8 Teiler.")
        self.play(Write(t))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Teiler kommen in Paaren. Prüfe der Reihe nach, bis sich die Paare wiederholen.")
        self.merksatz(t)
        self.pause(3.5)
