from matheo_stil import *

META = {
    "id": "gleichsetzungsverfahren",
    "titel": "Gleichsetzungsverfahren – zwei Mal y",
    "lernziele": ["M3K7-7b-3"],
    "uebungen": ["m3-7b-1", "m3-7b-text"],
    "kernidee": "Stehen beide Gleichungen nach y aufgelöst da, setzt man die rechten Seiten gleich. "
                "So entsteht eine Gleichung nur mit x. Danach x einsetzen und y ausrechnen.",
    "merksatz": "y = … und y = … → die beiden rechten Seiten gleichsetzen.",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Gleichsetzen")
        XL, XR = -3.4, 3.4
        a = MathTex("y", "=", "2x + 1", font_size=52).move_to(V(XL, 2.0))
        b = MathTex("y", "=", "x + 4", font_size=52).move_to(V(XR, 2.0))
        a[2].set_color(BLAU)
        b[2].set_color(GRUEN)
        txt = Text("Velo A: 1 Fr. + 2 Fr. pro Std.   Velo B: 4 Fr. + 1 Fr. pro Std.", font_size=24, color=GRAU).move_to(V(0, 2.75))

        # 1
        self.schritt("Zwei Velos zum Mieten. Wann kosten beide gleich viel? x = Stunden, y = Preis.")
        self.play(FadeIn(txt))
        self.play(Write(a), Write(b))
        self.pause(2.5)

        # 2
        g = MathTex("2x + 1", "=", "x + 4", font_size=56).move_to(V(0, 0.9))
        g[0].set_color(BLAU)
        g[2].set_color(GRUEN)
        self.schritt("Schritt 1: Beide Male steht y = … Also müssen die rechten Seiten gleich sein.")
        self.play(TransformFromCopy(a[2], g[0]), TransformFromCopy(b[2], g[2]), FadeIn(g[1]))
        self.pause(2.5)

        # 3
        r1 = formel(r"2x + 1 = x + 4 \quad | -x", 48).move_to(V(0, -0.1))
        r2 = formel(r"x + 1 = 4 \quad | -1", 48).move_to(V(0, -0.9))
        r3 = formel(r"x = 3", 52, color=ROT).move_to(V(0, -1.7))
        self.schritt("Schritt 2: Diese Gleichung hat nur noch x. Lösen: minus x, dann minus 1. x = 3.")
        self.play(Write(r1))
        self.play(Write(r2))
        self.play(Write(r3))
        self.pause(2.5)

        # 4
        y = formel(r"y = 3 + 4 = 7", 48, color=ROT).move_to(V(XR, -1.7))
        self.schritt("Schritt 3: x = 3 in eine Gleichung einsetzen: y = 3 + 4 = 7.")
        self.play(Write(y))
        self.pause(2.5)

        # 5
        p = formel(r"\text{Probe A: } 2 \cdot 3 + 1 = 7\ \checkmark", 40, color=GOLD).move_to(V(0, -2.5))
        self.schritt("Probe mit Velo A: 2 · 3 + 1 = 7. Nach 3 Stunden kosten beide 7 Fr.")
        self.play(Write(p))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Wenn zweimal y = … dasteht, die rechten Seiten gleichsetzen.")
        self.merksatz(g)
        self.pause(3.5)
