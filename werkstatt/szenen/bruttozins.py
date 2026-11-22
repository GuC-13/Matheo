from matheo_stil import *

META = {
    "id": "bruttozins-nettozins",
    "titel": "Bruttozins, Verrechnungssteuer, Nettozins",
    "lernziele": ["M3K4-4a-1"],
    "uebungen": ["m3-4a-netto", "m3-4a-jz"],
    "kernidee": "Die Bank schreibt den Zins gut (Gutschrift). Der Bruttozins ist der ganze Zins. Davon werden 35 % "
                "Verrechnungssteuer abgezogen; was bleibt, ist der Nettozins. Der Saldo ist der Kontostand nach allen "
                "Gutschriften und Lastschriften.",
    "merksatz": "Bruttozins − 35 % Verrechnungssteuer = Nettozins (65 %).",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Bruttozins und Nettozins")
        X = 3.3

        # 1
        self.schritt("Auf einem Sparkonto liegen 5000 Fr. Der Zinssatz ist 1 % pro Jahr.")
        k = formel(r"K = 5000 \text{ Fr.} \quad p = 1\,\%", 42).move_to(V(-2.8, 2.0))
        self.play(Write(k))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Bruttozins: 1 % von 5000 Fr. = 50 Fr.")
        f1 = formel(r"\text{Bruttozins} = 50 \text{ Fr.}", 42, color=BLAU).move_to(V(-2.8, 1.1))
        self.play(Write(f1))
        bar = Rectangle(width=5, height=0.6, stroke_width=0, fill_color=BLAU, fill_opacity=0.5).move_to(V(-3.3, -0.2))
        self.play(GrowFromEdge(bar, LEFT))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Der Staat behält 35 % als Verrechnungssteuer: 17.50 Fr.")
        vs = Rectangle(width=5 * 0.35, height=0.6, stroke_width=0, fill_color=ROT, fill_opacity=0.6).align_to(bar, RIGHT).align_to(bar, UP)
        self.play(FadeIn(vs))
        self.play(FadeIn(Text("35 %", font_size=24, color=ROT).next_to(vs, DOWN, 0.12)),
                  FadeIn(Text("65 %", font_size=24, color=GRUEN).next_to(bar, DOWN, 0.12).align_to(bar, LEFT)))
        f2 = formel(r"0{,}35 \cdot 50 = 17{,}50 \text{ Fr.}", 40, color=ROT).move_to(V(-2.8, -1.3))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Nettozins = 50 − 17.50 = 32.50 Fr. Das wird gutgeschrieben.")
        f3 = formel(r"\text{Nettozins} = 32{,}50 \text{ Fr.}", 42, color=GRUEN).move_to(V(X, 1.9))
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        self.schritt("Gutschrift: Geld kommt aufs Konto. Lastschrift: Geld geht weg. Saldo: der Kontostand.")
        g = VGroup(Text("Gutschrift  +", font_size=26, color=GRUEN), Text("Lastschrift  −", font_size=26, color=ROT),
                   Text("Saldo = Kontostand", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(V(X, 0.6))
        self.play(FadeIn(g))
        self.pause(2.0)

        # 6
        m = Text("Brutto − 35 % = Netto", font_size=30).move_to(V(X, -1.0))
        self.schritt("Merke: Vom Bruttozins gehen 35 % Verrechnungssteuer weg. Es bleibt der Nettozins.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
