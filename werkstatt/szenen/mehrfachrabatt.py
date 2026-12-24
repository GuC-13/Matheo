from matheo_stil import *

META = {
    "id": "mehrfachrabatt",
    "titel": "Zwei Rabatte nacheinander – nicht einfach addieren!",
    "lernziele": ["M2K5-5a-3"],
    "uebungen": ["m2-5a-mehrfach", "m2-5a-rabatt"],
    "kernidee": "Der zweite Rabatt wird vom schon reduzierten Preis berechnet. 20 % und dann 10 % ergeben nicht "
                "30 %, sondern 28 % Rabatt: 100 → 80 → 72.",
    "merksatz": "Rabatte nacheinander: Jeder Rabatt gilt vom neuen Preis.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zwei Rabatte nacheinander")
        X = 3.4
        K = 0.06

        def balken(wert, y, farbe):
            return Rectangle(width=wert * K, height=0.6, stroke_width=0, fill_color=farbe, fill_opacity=0.7).move_to(
                V(-6.0 + wert * K / 2, y))

        # 1
        self.schritt("Eine Jacke kostet 100 Fr. Es gibt 20 % Rabatt und danach nochmals 10 %.")
        b0 = balken(100, 1.8, BLAU)
        t0 = Text("100 Fr.", font_size=26).next_to(b0, RIGHT, 0.2)
        self.play(GrowFromEdge(b0, LEFT), FadeIn(t0))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: 20 % von 100 Fr. sind 20 Fr. Neuer Preis: 80 Fr.")
        b1 = balken(80, 0.8, BLAU)
        t1 = Text("80 Fr.", font_size=26).next_to(b1, RIGHT, 0.2)
        weg1 = Rectangle(width=20 * K, height=0.6, stroke_width=2, color=ROT, fill_color=ROT, fill_opacity=0.25).move_to(V(-6.0 + 90 * K, 1.8))
        self.play(FadeIn(weg1))
        self.play(GrowFromEdge(b1, LEFT), FadeIn(t1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Die 10 % gelten jetzt von 80 Fr. Das sind nur 8 Fr. Neuer Preis: 72 Fr.")
        b2 = balken(72, -0.2, GRUEN)
        t2 = Text("72 Fr.", font_size=26).next_to(b2, RIGHT, 0.2)
        weg2 = Rectangle(width=8 * K, height=0.6, stroke_width=2, color=ROT, fill_color=ROT, fill_opacity=0.25).move_to(V(-6.0 + 76 * K, 0.8))
        self.play(FadeIn(weg2))
        self.play(GrowFromEdge(b2, LEFT), FadeIn(t2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Insgesamt sind es 28 Fr., also 28 % Rabatt – nicht 30 %!")
        f = formel(r"100 \cdot 0.8 \cdot 0.9 = 72", 42, color=GRUEN).move_to(V(X + 0.8, 1.8))
        g = formel(r"\text{Rabatt: } 28\,\% \neq 30\,\%", 42, color=ROT).move_to(V(X + 0.8, 0.9))
        self.play(Write(f))
        self.play(Write(g))
        self.pause(2.5)

        # 5
        m = Text("Jeder Rabatt gilt\nvom neuen Preis", font_size=30).move_to(V(0, -1.8))
        self.schritt("Merke: Bei Rabatten nacheinander gilt jeder Rabatt vom neuen, kleineren Preis.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
