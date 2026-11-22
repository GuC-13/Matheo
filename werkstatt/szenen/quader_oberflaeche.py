from matheo_stil import *

META = {
    "id": "quader-oberflaeche",
    "titel": "Oberfläche eines Quaders – sechs Rechtecke im Netz",
    "lernziele": ["M1K9-9b-4", "M3K5-5d-2"],
    "uebungen": ["9b-surf", "9b-quader"],
    "kernidee": "Faltet man einen Quader auf, sieht man 6 Rechtecke, je zwei gleiche. Die Oberfläche ist die Summe: "
                "O = 2·(a·b + a·c + b·c). Beim Würfel sind alle 6 Flächen gleich: O = 6·a².",
    "merksatz": "Quader: O = 2 · (ab + ac + bc). Würfel: O = 6 · a².",
}

E = 0.42


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Oberfläche eines Quaders")
        X = 3.3
        a, b, c = 5, 3, 2   # Länge, Breite, Höhe

        def rr(w, h, x, y, farbe, txt):
            r = Rectangle(width=w * E, height=h * E, color=TINTE, stroke_width=3, fill_color=farbe, fill_opacity=0.5)
            r.move_to(V(x, y))
            return VGroup(r, Text(txt, font_size=20).move_to(r))

        x0, y0 = -3.6, -0.15
        boden = rr(a, b, x0, y0, BLAU, "5·3")
        deckel = rr(a, b, x0, y0 + (b + 2 * c) * E / 2 + (b * E) / 2 - b * E / 2 + c * E + b * E / 2 - b * E / 2, BLAU, "5·3")
        vorne = rr(a, c, x0, y0 - (b + c) * E / 2, GRUEN, "5·2")
        hinten = rr(a, c, x0, y0 + (b + c) * E / 2, GRUEN, "5·2")
        deckel.move_to(V(x0, y0 + (b / 2 + c + b / 2) * E))
        links = rr(c, b, x0 - (a + c) * E / 2, y0, GELB, "2·3")
        rechts = rr(c, b, x0 + (a + c) * E / 2, y0, GELB, "2·3")
        netz = [boden, vorne, hinten, deckel, links, rechts]
        mass = Text("Quader: 5 cm · 3 cm · 2 cm", font_size=26).move_to(V(X, 2.4))

        # 1
        self.schritt("Ein Quader ist 5 cm lang, 3 cm breit und 2 cm hoch. Wir falten ihn auf.")
        self.play(FadeIn(mass))
        self.play(LaggedStart(*[FadeIn(n) for n in netz], lag_ratio=0.25))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Es sind 6 Rechtecke. Je zwei sind gleich – sie haben die gleiche Farbe.")
        self.play(*[Indicate(n) for n in (boden, deckel)])
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Jedes Paar ausrechnen: 2 · 15, 2 · 10 und 2 · 6.")
        f = VGroup(formel(r"2\cdot 15 = 30", 38, color=BLAU), formel(r"2\cdot 10 = 20", 38, color=GRUEN),
                   formel(r"2\cdot 6 = 12", 38, color="#C2850C")
                   ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(V(X, 1.0))
        self.play(LaggedStart(*[Write(z) for z in f], lag_ratio=0.5))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Alles zusammenzählen. Die Oberfläche ist 62 cm².")
        o = formel(r"O = 30 + 20 + 12 = 62\text{ cm}^2", 40, color=ROT).move_to(V(X, -0.4))
        self.play(Write(o))
        self.pause(2.0)

        # 5
        self.schritt("Beim Würfel sind alle 6 Flächen gleich gross: O = 6 · a².")
        w = formel(r"\text{Würfel: } O = 6\cdot a^2", 40, color=VIOLETT).move_to(V(X, -1.2))
        self.play(Write(w))
        self.pause(2.0)

        # 6
        m = formel(r"O = 2\cdot(ab + ac + bc)", 42).move_to(V(X, -2.2))
        self.schritt("Merke: Oberfläche Quader = 2 mal (ab + ac + bc).")
        self.play(Write(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
