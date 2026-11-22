from matheo_stil import *

META = {
    "id": "prozent-hunderterfeld",
    "titel": "Prozent heisst «von hundert»",
    "lernziele": ["M1K3-3b-3"],
    "uebungen": ["3b-wert", "3b-b2p", "3b-p2b"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Im Hunderterfeld ist 1 % ein Feld. 25 % sind 25 von 100 Feldern und zugleich ein Viertel. "
                "Prozentanteile einer Grösse findet man über 10 % oder 1 %.",
    "merksatz": "1 % = 1/100. Prozentanteil: zuerst 1 % (: 100) oder 10 % (: 10) bestimmen, dann vervielfachen.",
}

Z = 0.42
GX, GY = -6.5, -2.2             # Hunderterfeld: linke untere Ecke
SX0, SW, SY, SH = -1.3, 0.78, -0.55, 0.7   # Prozentstreifen


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Prozent heisst «von hundert»")
        zelle = lambda i, j: Square(Z, color=TINTE, stroke_width=1.5).move_to(V(GX + (i + 0.5) * Z, GY + (j + 0.5) * Z))

        # 1 — Hunderterfeld
        feld = VGroup(*[zelle(i, j) for j in range(10) for i in range(10)])
        t0 = formel(r"100\ \text{Felder} = 100\,\%", 40).move_to(V(GX + 5 * Z, GY + 10 * Z + 0.4))
        self.schritt("Prozent heisst «von hundert». Das ganze Feld hat 100 Felder: das sind 100 %.")
        self.play(FadeIn(feld, lag_ratio=0.01), run_time=2)
        self.play(Write(t0))
        self.pause(2.5)

        # 2 — 25 Felder
        block = VGroup(*[zelle(i, j).set_fill(BLAU, 0.65) for j in range(5) for i in range(5)])
        f1 = formel(r"25\,\% = \frac{25}{100}", 46).move_to(V(0.6, 1.9))
        self.schritt("25 Felder sind gefärbt: 25 von 100, also 25 Hundertstel oder 25 %.")
        self.play(FadeIn(block, lag_ratio=0.04), run_time=1.8)
        self.play(Write(f1))
        self.pause(2.5)

        # 3 — ein Viertel
        viertel = VGroup(*[Square(5 * Z, color=ROT, stroke_width=6).move_to(V(GX + (2.5 + 5 * a) * Z, GY + (2.5 + 5 * b) * Z))
                           for a, b in [(0, 0), (1, 0), (1, 1), (0, 1)]])
        f2 = formel(r"= \frac{1}{4}", 46).next_to(f1, RIGHT, buff=0.25)
        self.schritt("Der Block passt genau viermal ins ganze Feld: 25 % ist ein Viertel.")
        self.play(Create(viertel, lag_ratio=0.6), run_time=2.4)
        self.play(Write(f2))
        self.pause(2.5)

        # 4 — Prozentstreifen: 10 %
        teile = VGroup(*[Rectangle(width=SW, height=SH, color=TINTE, stroke_width=3).move_to(V(SX0 + (i + 0.5) * SW, SY)) for i in range(10)])
        ganz = formel(r"250\ \text{cm} = 100\,\%", 38).move_to(V(SX0 + 5 * SW, SY + 0.75))
        z10 = formel(r"10\,\% = 250\ \text{cm} : 10 = 25\ \text{cm}", 38).move_to(V(SX0 + 5 * SW, SY - 0.95))
        self.schritt("Aufgabe: 30 % von 250 cm. Zuerst 10 % bestimmen – das Ganze durch 10 teilen.")
        self.play(FadeOut(viertel), Create(teile, lag_ratio=0.1), Write(ganz), run_time=1.6)
        self.play(teile[0].animate.set_fill(GELB, 0.8), Write(z10))
        self.pause(3)

        # 5 — 30 %
        z30 = formel(r"30\,\% = 3 \cdot 25\ \text{cm} = 75\ \text{cm}", 42).move_to(V(SX0 + 5 * SW, SY - 1.8))
        self.schritt("30 % sind drei solche Teile: 3 · 25 cm = 75 cm.")
        self.play(teile[1].animate.set_fill(GELB, 0.8), run_time=0.6)
        self.play(teile[2].animate.set_fill(GELB, 0.8), run_time=0.6)
        self.play(Write(z30))
        self.merksatz(z30)
        self.pause(3)

        # 6 — Merksatz
        self.schritt("Immer so: zuerst 1 % oder 10 % bestimmen, dann vervielfachen.")
        self.play(Indicate(z10, color=ROT, scale_factor=1.05))
        self.pause(3.5)
