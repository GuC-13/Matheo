from matheo_stil import *

META = {
    "id": "terme-mit-bruechen",
    "titel": "Terme mit Brüchen und Klammern ausrechnen und vereinfachen",
    "lernziele": ["M2K1-1b-2", "M2K1-1b-6"],
    "uebungen": ["m2-1b-add", "m2-1b-mul"],
    "kernidee": "Zuerst die Klammer: Brüche gleichnamig machen und addieren. Dann malrechnen: Zähler mal Zähler, "
                "Nenner mal Nenner, kürzen. Mit Variablen geht es genauso: x/2 + x/3 = 3x/6 + 2x/6 = 5x/6.",
    "merksatz": "Klammer zuerst. Plus: gleichnamig machen. Mal: Zähler · Zähler, Nenner · Nenner.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Terme mit Brüchen")
        X = 3.2

        # 1
        self.schritt("Wir rechnen diesen Term aus. Zuerst kommt die Klammer.")
        t = MathTex(r"\left(\frac{1}{2} + \frac{1}{3}\right) \cdot \frac{6}{5}", font_size=48).move_to(V(-3.2, 2.1))
        self.play(Write(t))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: In der Klammer gleichnamig machen: Halbe und Drittel werden zu Sechsteln.")
        z1 = MathTex(r"= \left(\frac{3}{6} + \frac{2}{6}\right) \cdot \frac{6}{5}", font_size=46).move_to(V(-2.9, 0.85))
        z2 = MathTex(r"= \frac{5}{6} \cdot \frac{6}{5}", font_size=46, color=BLAU).move_to(V(-3.9, -0.4))
        self.play(Write(z1))
        self.play(Write(z2))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Mal rechnen: Zähler mal Zähler, Nenner mal Nenner. 30 durch 30 gibt 1.")
        z3 = MathTex(r"= \frac{30}{30} = 1", font_size=46, color=GRUEN).move_to(V(-4.0, -1.65))
        self.play(Write(z3))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Mit Variablen geht es genauso. x halbe plus x drittel gibt fünf Sechstel x.")
        v1 = MathTex(r"\frac{x}{2} + \frac{x}{3}", font_size=48).move_to(V(X, 2.1))
        v2 = MathTex(r"= \frac{3x}{6} + \frac{2x}{6}", font_size=48).move_to(V(X, 0.85))
        v3 = MathTex(r"= \frac{5x}{6}", font_size=48, color=VIOLETT).move_to(V(X - 0.5, -0.4))
        self.play(Write(v1))
        self.play(Write(v2))
        self.play(Write(v3))
        self.pause(2.5)

        # 5
        m = Text("Klammer zuerst. Plus: gleichnamig machen.\nMal: Zähler · Zähler, Nenner · Nenner", font_size=24).move_to(V(2.5, -1.75))
        self.schritt("Merke: Klammer zuerst. Bei plus gleichnamig machen. Bei mal oben mal oben, unten mal unten.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
