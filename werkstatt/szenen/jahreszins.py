from matheo_stil import *

META = {
    "id": "jahreszins-berechnen",
    "titel": "Jahreszins – was gibt die Bank dazu?",
    "lernziele": ["M3K4-4a-2"],
    "uebungen": ["m3-4a-jz"],
    "kernidee": "Der Zinssatz sagt, wie viele Prozent des Kapitals man in einem Jahr dazubekommt. "
                "Zuerst 1 % ausrechnen (durch 100), dann mal den Zinssatz.",
    "merksatz": "Jahreszins = Kapital : 100 · Zinssatz",
}

Z = 0.42
X0, Y0 = -6.1, 1.95          # linke obere Ecke des Hunderterfelds


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel Zins gibt es?")
        X = 3.0
        felder = VGroup(*[Square(Z, color=TINTE, stroke_width=1.5, fill_color=GRUEN, fill_opacity=0.35)
                          .move_to(V(X0 + Z / 2 + Z * c, Y0 - Z / 2 - Z * r)) for r in range(10) for c in range(10)])
        kap = formel(r"2000\ \text{Fr.}", 40).move_to(V(X0 + 2.1, Y0 + 0.3))

        # 1
        self.schritt("Du legst 2000 Fr. auf die Bank. Dieses Geld heisst Kapital. Es ist 100 %.")
        self.play(LaggedStart(*[FadeIn(f) for f in felder], lag_ratio=0.01), run_time=1.5)
        self.play(Write(kap))
        self.pause(2.5)

        # 2
        zs = formel(r"\text{Zinssatz: } 1.5\,\%", 44).move_to(V(X, 2.1))
        self.schritt("Die Bank gibt 1.5 % Zins pro Jahr. Das ist der Zinssatz.")
        self.play(Write(zs))
        self.pause(2.0)

        # 3 – 1 %
        eins = formel(r"1\,\% = 2000 : 100 = 20\ \text{Fr.}", 40).move_to(V(X, 0.9))
        self.schritt("Schritt 1: 1 % ist ein Feld von 100. 2000 : 100 = 20 Fr.")
        self.play(felder[0].animate.set_fill(GELB, 1))
        self.play(Write(eins))
        self.pause(2.5)

        # 4 – 1.5 %
        halb = Rectangle(width=Z / 2, height=Z, color=TINTE, stroke_width=1.5, fill_color=GELB, fill_opacity=1) \
            .move_to(felder[1].get_center() + V(-Z / 4, 0))
        drei = formel(r"1.5\,\% = 20 \cdot 1.5 = 30\ \text{Fr.}", 40, color=ROT).move_to(V(X, -0.2))
        self.schritt("Schritt 2: 1.5 % ist eineinhalb Felder: 20 · 1.5 = 30 Fr.")
        self.play(FadeIn(halb))
        self.play(Write(drei))
        self.pause(2.5)

        # 5 – nach einem Jahr
        neu = formel(r"2000 + 30 = 2030\ \text{Fr.}", 40, color=GRUEN).move_to(V(X, -1.3))
        self.schritt("Nach einem Jahr kommen 30 Fr. Zins dazu. Jetzt hast du 2030 Fr.")
        self.play(Write(neu))
        self.pause(2.5)

        # 6
        f = formel(r"\text{Jahreszins} = \text{Kapital} : 100 \cdot \text{Zinssatz}", 34).move_to(V(X, -2.3))
        self.schritt("Merke: Kapital durch 100 gibt 1 %. Dann mal den Zinssatz.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
