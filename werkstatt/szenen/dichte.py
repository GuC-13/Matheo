from matheo_stil import *

META = {
    "id": "dichte-masse-volumen",
    "titel": "Dichte – wie schwer ist 1 cm³?",
    "lernziele": ["M3K5-5d-3"],
    "uebungen": ["m3-5d-dichte"],
    "kernidee": "Die Dichte sagt, wie viele Gramm 1 cm³ eines Stoffes wiegt. "
                "Masse = Dichte · Volumen; rückwärts Volumen = Masse : Dichte und Dichte = Masse : Volumen.",
    "merksatz": "Masse = Dichte · Volumen (m = ρ · V)",
}

GOLD = "#C2850C"
Q = 0.5


def wuerfel(x, y, farbe, a=Q):
    vorne = Square(a, color=TINTE, stroke_width=2, fill_color=farbe, fill_opacity=0.75).move_to(V(x, y))
    d = a * 0.35
    oben = Polygon(V(x - a / 2, y + a / 2), V(x - a / 2 + d, y + a / 2 + d), V(x + a / 2 + d, y + a / 2 + d), V(x + a / 2, y + a / 2),
                   color=TINTE, stroke_width=2, fill_color=farbe, fill_opacity=0.45)
    seite = Polygon(V(x + a / 2, y - a / 2), V(x + a / 2 + d, y - a / 2 + d), V(x + a / 2 + d, y + a / 2 + d), V(x + a / 2, y + a / 2),
                    color=TINTE, stroke_width=2, fill_color=farbe, fill_opacity=0.3)
    return VGroup(vorne, oben, seite)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Was ist Dichte?")
        X = 3.4
        holz = wuerfel(-5.0, 1.5, "#C8A06A", 0.9)
        eisen = wuerfel(-2.6, 1.5, GRAU, 0.9)
        th = Text("Holz", font_size=26).move_to(V(-5.0, 0.65))
        te = Text("Eisen", font_size=26).move_to(V(-2.6, 0.65))

        # 1
        self.schritt("Zwei gleich grosse Würfel: einer aus Holz, einer aus Eisen. Welcher ist schwerer?")
        self.play(FadeIn(holz), FadeIn(eisen), Write(th), Write(te))
        self.pause(2.5)

        # 2
        mh = formel(r"0.5\ \text{g}", 36).move_to(V(-5.0, 2.45))
        me = formel(r"7.9\ \text{g}", 36, color=ROT).move_to(V(-2.6, 2.45))
        self.schritt("Je 1 cm³: Holz wiegt etwa 0.5 g, Eisen 7.9 g. Das ist die Dichte.")
        self.play(Write(mh), Write(me))
        d = formel(r"\text{Dichte Eisen} = 7.9\ \text{g/cm}^3", 38, color=ROT).move_to(V(X, 2.0))
        self.play(Write(d))
        self.pause(2.5)

        # 3
        self.schritt("Schritt 1: Ein Eisenstück hat 10 cm³. Jeder cm³ wiegt 7.9 g.")
        reihe = VGroup(*[wuerfel(-5.6 + 0.58 * i, -0.8, GRAU) for i in range(10)])
        self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.2) for w in reihe], lag_ratio=0.1), run_time=1.5)
        zv = formel(r"10\ \text{cm}^3", 34).move_to(V(-3.0, -1.45))
        self.play(Write(zv))
        self.pause(2.0)

        # 4
        m = formel(r"\text{Masse} = 7.9 \cdot 10 = 79\ \text{g}", 40, color=GOLD).move_to(V(X, 0.8))
        self.schritt("Schritt 2: Masse = Dichte · Volumen. 7.9 · 10 = 79 g.")
        self.play(Write(m))
        self.pause(2.5)

        # 5
        v = formel(r"\text{Volumen} = 158 : 7.9 = 20\ \text{cm}^3", 40, color=BLAU).move_to(V(X, -0.4))
        self.schritt("Rückwärts: Ein Eisenstück wiegt 158 g. Volumen = 158 : 7.9 = 20 cm³.")
        self.play(Write(v))
        self.pause(3.0)

        # 6
        f = formel(r"m = \rho \cdot V", 54).move_to(V(X, -1.7))
        self.schritt("Merke: Masse = Dichte mal Volumen. Rückwärts rechnet man mit «durch».")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
