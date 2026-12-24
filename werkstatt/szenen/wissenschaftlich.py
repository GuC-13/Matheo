from matheo_stil import *

META = {
    "id": "wissenschaftliche-schreibweise",
    "titel": "Wissenschaftliche Schreibweise für riesige und winzige Zahlen",
    "lernziele": ["M3K3-3a-3", "M3K3-3a-4"],
    "uebungen": ["m3-3a-sci", "m3-3a-negexp", "m3-3a-negexp-mc"],
    "kernidee": "Man schreibt eine Zahl als Zahl zwischen 1 und 10 mal eine Zehnerpotenz. Der Exponent zählt, um wie viele "
                "Stellen der Dezimalpunkt wandert: nach links positiv, nach rechts negativ. Zum Ordnen vergleicht man zuerst die Exponenten.",
    "merksatz": "Zahl zwischen 1 und 10 mal 10 hoch n. Grösserer Exponent = grössere Zahl.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wissenschaftliche Schreibweise")
        X = 3.2

        # 1
        self.schritt("Die Sonne ist 150 000 000 km entfernt. Das sind viele Nullen!")
        z = formel(r"150\,000\,000", 54).move_to(V(-2.6, 2.0))
        self.play(Write(z))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Dezimalpunkt nach links schieben, bis 1.5 dasteht (zwischen 1 und 10).")
        xz = (z[0][0].get_right()[0] + z[0][1].get_left()[0]) / 2      # zwischen 1 und 5
        pf = Arrow(V(z.get_right()[0], 2.45), V(xz, 2.45), color=ROT, buff=0, stroke_width=4)
        self.play(GrowArrow(pf), FadeIn(Text("8 Stellen", font_size=26, color=ROT).next_to(pf, UP, 0.08)))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Der Punkt ist 8 Stellen gewandert. Also mal 10 hoch 8.")
        f = formel(r"1.5 \cdot 10^{8} \text{ km}", 54, color=BLAU).move_to(V(-2.6, 1.0))
        self.play(Write(f))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Winzige Zahlen: Punkt nach rechts, der Exponent wird negativ.")
        f2 = formel(r"0.000\,07 \text{ m} = 7 \cdot 10^{-5} \text{ m}", 46, color=ROT).move_to(V(-1.6, -0.2))
        self.play(Write(f2))
        self.pause(2.0)

        # 5
        self.schritt("Ordnen: Zuerst die Exponenten vergleichen. 9 · 10³ < 2 · 10⁴ < 1.5 · 10⁸.")
        f3 = formel(r"9 \cdot 10^{3} < 2 \cdot 10^{4} < 1.5 \cdot 10^{8}", 42, color=VIOLETT).move_to(V(-1.6, -1.3))
        self.play(Write(f3))
        self.pause(2.5)

        # 6
        m = Text("Zahl von 1 bis 10 · 10ⁿ", font_size=30).move_to(V(X + 0.6, 1.4))
        self.schritt("Merke: Zahl zwischen 1 und 10 mal 10 hoch n. Der Exponent zählt die Stellen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
