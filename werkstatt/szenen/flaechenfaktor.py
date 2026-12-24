from matheo_stil import *

META = {
    "id": "aehnlichkeit-flaechenfaktor",
    "titel": "Doppelt so lang, viermal so gross – der Flächenfaktor k²",
    "lernziele": ["M3K2-2a-5"],
    "uebungen": ["m3-2b-surf", "m3-2b-vol", "m3-2a-faktor"],
    "kernidee": "Wird eine Figur mit dem Ähnlichkeitsfaktor k vergrössert, wird ihre Fläche mit k² vergrössert, weil Länge und "
                "Breite beide mal k gehen. k = 2 gibt die vierfache Fläche, k = 3 die neunfache. Bei Körpern wird das Volumen mit k³ vergrössert.",
    "merksatz": "Längen mal k → Fläche mal k², Volumen mal k³.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Der Flächenfaktor")
        X = 3.3
        s = 0.75                 # ein Feld, überall gleich gross

        # 1
        self.schritt("Ein Quadrat wird doppelt so lang und doppelt so breit. Wie viel grösser ist die Fläche?")
        q1 = Square(s, color=BLAU, fill_color=BLAU, fill_opacity=0.4, stroke_width=4).move_to(V(-5.8, 2.1))
        self.play(FadeIn(q1))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Ähnlichkeitsfaktor k = 2, Seiten mal 2. Das gibt 2 mal 2 Felder.")
        q2 = VGroup(*[Square(s, color=BLAU, fill_color=BLAU, fill_opacity=0.4, stroke_width=4).move_to(V(-4.2 + s * i, 2.1 - s * j))
                      for j in range(2) for i in range(2)])
        self.play(TransformFromCopy(q1, q2[0]))
        self.play(LaggedStart(*[FadeIn(q) for q in q2[1:]], lag_ratio=0.3))
        self.play(FadeIn(formel(r"k = 2 \;\Rightarrow\; 4\text{-mal}", 40, color=BLAU).move_to(V(X, 1.6))))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Mit Faktor 3 sind es 3 mal 3 = 9 Felder.")
        q3 = VGroup(*[Square(s, color=ROT, fill_color=ROT, fill_opacity=0.35, stroke_width=3).move_to(V(-5.8 + s * i, 0.2 - s * j))
                      for j in range(3) for i in range(3)])
        self.play(LaggedStart(*[FadeIn(q) for q in q3], lag_ratio=0.1))
        self.play(FadeIn(formel(r"k = 3 \;\Rightarrow\; 9\text{-mal}", 40, color=ROT).move_to(V(X, 0.7))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Länge und Breite gehen beide mal k. Darum Fläche mal k · k = k².")
        f = formel(r"A' = k^2 \cdot A", 50, color=GRUEN).move_to(V(-1.2, -1.1))
        self.play(Write(f))
        self.pause(2.0)

        # 5
        self.schritt("Bei Körpern kommt die Höhe dazu: Volumen mal k³. Mit k = 2 also 8-mal.")
        f2 = formel(r"V' = k^3 \cdot V", 44, color=VIOLETT).move_to(V(X, -0.3))
        self.play(Write(f2))
        self.pause(2.0)

        # 6
        m = Text("Länge · k\nFläche · k²\nVolumen · k³", font_size=28).move_to(V(X, -1.9))
        self.schritt("Merke: Längen mal k, Flächen mal k², Volumen mal k³.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
