from matheo_stil import *

META = {
    "id": "gleichung-mit-bruechen",
    "titel": "Gleichungen mit Brüchen – mit dem gemeinsamen Nenner malnehmen",
    "lernziele": ["M2K1-1c-2", "M3K6-6a-5", "M2K1-1c-1"],
    "uebungen": ["m2-1c-fraceq", "m2-1c-eq"],
    "kernidee": "Stehen Brüche in einer Gleichung, multipliziert man beide Seiten mit dem gemeinsamen Nenner. Dann "
                "verschwinden die Brüche, und man löst wie gewohnt. Probe nicht vergessen.",
    "merksatz": "Beide Seiten mal den gemeinsamen Nenner – dann sind die Brüche weg.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Gleichungen mit Brüchen")
        X = 3.4

        # 1
        self.schritt("Die Hälfte einer Zahl plus ein Drittel davon ergibt 10. Welche Zahl ist es?")
        g = MathTex(r"\frac{x}{2} + \frac{x}{3} = 10", font_size=58, color=BLAU).move_to(V(-3.0, 2.0))
        self.play(Write(g))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Der gemeinsame Nenner von 2 und 3 ist 6. Beide Seiten mal 6 nehmen.")
        z1 = MathTex(r"6\cdot\frac{x}{2} + 6\cdot\frac{x}{3} = 6\cdot 10", font_size=48).move_to(V(-2.6, 0.65))
        self.play(Write(z1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Kürzen – die Brüche verschwinden.")
        z2 = formel(r"3x + 2x = 60", 50).move_to(V(-3.0, -0.5))
        self.play(Write(z2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Zusammenfassen und durch 5 teilen. x ist 12.")
        z3 = formel(r"5x = 60 \;\Rightarrow\; x = 12", 50, color=GRUEN).move_to(V(-2.8, -1.5))
        self.play(Write(z3))
        self.pause(2.0)

        # 5
        self.schritt("Probe: Die Hälfte von 12 ist 6, ein Drittel ist 4. Zusammen 10. Stimmt!")
        p = formel(r"6 + 4 = 10\;\checkmark", 44, color=VIOLETT).move_to(V(X, -0.3))
        self.play(Write(p))
        self.pause(2.0)

        # 6
        m = Text("Beide Seiten mal den\ngemeinsamen Nenner\n→ Brüche weg", font_size=28).move_to(V(X, 1.5))
        self.schritt("Merke: Beide Seiten mit dem gemeinsamen Nenner malnehmen. Dann sind die Brüche weg.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
