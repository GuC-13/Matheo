from matheo_stil import *

META = {
    "id": "kugel-radius-rueckwaerts",
    "titel": "Kugel: Radius aus dem Volumen – rückwärts rechnen",
    "lernziele": ["M3K5-5a-3"],
    "uebungen": ["m3-5a-radius", "m3-5a-kugel"],
    "kernidee": "Die Volumenformel ist eine Kette von Rechnungen (hoch 3, mal 4, mal π, durch 3). "
                "Rückwärts kehrt man jede Rechnung um und beginnt hinten: mal 3, durch 4, durch π, dritte Wurzel.",
    "merksatz": "V = 4 · r³ · π : 3 → rückwärts: V · 3 : 4 : π, dann die 3. Wurzel ziehen.",
}

GOLD = "#C2850C"
XS = [-5.8, -2.9, 0.0, 2.9, 5.8]
YV, YR = 1.7, -0.6


def kette(knoten, ops, y, farbe, op_farbe):
    k = VGroup(*[formel(t, 40, color=farbe).move_to(V(x, y)) for t, x in zip(knoten, XS)])
    pf = VGroup()
    for i, o in enumerate(ops):
        a = Arrow(V(XS[i] + 0.6, y), V(XS[i + 1] - 0.6, y), buff=0, stroke_width=4, color=op_farbe, tip_length=0.2)
        t = formel(o, 32, color=op_farbe).next_to(a, UP, buff=0.12)
        pf.add(VGroup(a, t))
    return k, pf


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie gross ist der Radius?")

        # 1
        ball = VGroup(Circle(0.75, color=TINTE, stroke_width=4, fill_color=ROT, fill_opacity=0.5),
                      Ellipse(width=1.5, height=0.4, color=TINTE, stroke_width=2)).move_to(V(0, 0.6))
        frage = formel(r"V = 113\ \text{cm}^3, \quad r = \ ?", 44).move_to(V(0, -1.2))
        self.schritt("Ein Ball hat ein Volumen von 113 cm³. Wie gross ist sein Radius r?")
        self.play(FadeIn(ball))
        self.play(Write(frage))
        self.pause(2.5)

        # 2 – vorwärts
        kv, pv = kette(["r", "r^3", r"4r^3", r"4r^3\pi", "V"], [r"\text{hoch } 3", r"\cdot 4", r"\cdot \pi", ":3"], YV, TINTE, BLAU)
        self.schritt("So rechnet man das Volumen: r hoch 3, mal 4, mal Pi, durch 3.")
        self.play(FadeOut(ball), frage.animate.scale(0.75).move_to(V(0, -2.3)))
        self.play(Write(kv[0]))
        for i in range(4):
            self.play(GrowArrow(pv[i][0]), FadeIn(pv[i][1]), Write(kv[i + 1]), run_time=0.7)
        self.pause(2.0)

        # 3 – rückwärts Idee
        kr, pr = kette(["r=3", "27", "84.75", "339", "113"], [r"\sqrt[3]{\ }", r":\pi", ":4", r"\cdot 3"], YR, ROT, ROT)
        kr[0].shift(LEFT * 0.3)
        for p in pr:          # Pfeile zeigen von rechts nach links
            p[0].rotate(PI)
        self.schritt("Schritt 1: Rückwärts rechnen. Hinten anfangen und jede Rechnung umkehren.")
        self.play(Write(kr[4]))
        self.play(GrowArrow(pr[3][0]), FadeIn(pr[3][1]))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 2: 113 · 3 = 339. Dann 339 : 4 = 84.75. Dann 84.75 : Pi ≈ 27.")
        self.play(Write(kr[3]))
        self.play(GrowArrow(pr[2][0]), FadeIn(pr[2][1]), Write(kr[2]))
        self.play(GrowArrow(pr[1][0]), FadeIn(pr[1][1]), Write(kr[1]))
        self.pause(2.5)

        # 5
        w = formel(r"3 \cdot 3 \cdot 3 = 27", 40, color=GOLD).move_to(V(-4.4, -1.6))
        self.schritt("Schritt 3: Welche Zahl gibt dreimal mit sich selbst mal 27? 3 · 3 · 3 = 27. Also r = 3 cm.")
        self.play(GrowArrow(pr[0][0]), FadeIn(pr[0][1]))
        self.play(Write(kr[0]), Write(w))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Rückwärts rechnen heisst: hinten beginnen und jede Rechnung umkehren.")
        self.merksatz(kr[0], ROT)
        self.pause(3.5)
