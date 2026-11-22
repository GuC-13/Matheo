from matheo_stil import *

META = {
    "id": "kugel-oberflaeche-vier-kreise",
    "titel": "Oberfläche der Kugel – vier Kreise Schale",
    "lernziele": ["M3K5-5a-5"],
    "uebungen": ["m3-5a-kugel-ober", "m2-8-kugel-surf"],
    "kernidee": "Die Schale einer Kugel reicht genau für vier Kreise mit dem gleichen Radius. "
                "Darum ist die Oberfläche 4 · r · r · π.",
    "merksatz": "O Kugel = 4 · r · r · π = 4πr²",
}

ORANGE = "#E8892B"
GOLD = "#C2850C"
RK = 0.9
KZ = V(-5.3, 0.9)
KREISE = [V(-2.9, 1.8), V(-1.1, 1.8), V(-2.9, 0.0), V(-1.1, 0.0)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel Schale hat eine Kugel?")
        X = 3.6
        kugel = VGroup(Circle(RK, color=TINTE, stroke_width=4, fill_color=ORANGE, fill_opacity=0.75).move_to(KZ),
                       Ellipse(width=2 * RK, height=0.55, color=TINTE, stroke_width=2).move_to(KZ))
        r1 = Line(KZ, KZ + V(RK, 0), color=ROT, stroke_width=5)
        lr = formel("r", 36, color=ROT).move_to(KZ + V(RK / 2, 0.45))

        # 1
        self.schritt("Eine Orange ist eine Kugel. Ihre Schale ist die Oberfläche der Kugel.")
        self.play(FadeIn(kugel))
        self.play(Create(r1), Write(lr))
        self.pause(2.5)

        # 2
        self.schritt("Ein Kreis mit dem gleichen Radius r hat die Fläche r · r · Pi.")
        kr = [Circle(RK, color=TINTE, stroke_width=3).move_to(c) for c in KREISE]
        kf = formel(r"\text{Kreis} = r \cdot r \cdot \pi", 40).move_to(V(X, 2.0))
        self.play(Create(kr[0]))
        self.play(Write(kf))
        self.pause(2.5)

        # 3
        self.schritt("Wir schälen die Orange. Mit der Schale füllen wir genau 4 solche Kreise.")
        self.play(*[Create(k) for k in kr[1:]])
        for k in kr:
            stueck = kugel[0].copy().set_stroke(width=0)
            self.play(Transform(stueck, k.copy().set_fill(ORANGE, 0.75).set_stroke(TINTE, 3)), run_time=0.8)
        self.play(kugel[0].animate.set_fill(opacity=0.12))
        self.pause(2.0)

        # 4
        o = formel(r"O = 4 \cdot r \cdot r \cdot \pi", 46, color=ROT).move_to(V(X, 0.8))
        self.schritt("Also ist die Oberfläche 4-mal so gross wie ein Kreis: 4 · r · r · Pi.")
        self.play(Write(o))
        self.pause(2.5)

        # 5
        b1 = formel(r"r = 5\ \text{cm}", 38).move_to(V(X, -0.4))
        b2 = formel(r"O = 4 \cdot 5 \cdot 5 \cdot \pi \approx 314\ \text{cm}^2", 38, color=GOLD).move_to(V(X, -1.3))
        self.schritt("Beispiel: r = 5 cm. Dann ist O = 4 · 5 · 5 · Pi, also etwa 314 cm².")
        self.play(Write(b1))
        self.play(Write(b2))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Die Kugelschale reicht für 4 Kreise mit dem gleichen Radius.")
        self.merksatz(o)
        self.pause(3.5)
