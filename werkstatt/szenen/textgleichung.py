from matheo_stil import *

META = {
    "id": "textgleichung",
    "titel": "Textaufgaben mit Gleichungen lösen",
    "lernziele": ["M1K8-8b-2", "M3K7-7a-2", "M3K6-6a-7"],
    "uebungen": ["8b-text", "8b-1", "m3-7b-text"],
    "kernidee": "Die gesuchte Zahl heisst x. Den Text Satz für Satz in einen Term übersetzen und mit dem Ergebnis "
                "gleichsetzen. Dann die Gleichung Schritt für Schritt lösen und die Probe machen.",
    "merksatz": "Gesucht = x. Text übersetzen, Gleichung lösen, Probe machen.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Textaufgaben mit Gleichungen")
        X = 3.2
        t = Text("«Ich denke mir eine Zahl.\nIch nehme sie mal 3\nund zähle 7 dazu.\nDas Ergebnis ist 25.»", font_size=28).move_to(V(-3.6, 1.2))

        # 1
        self.schritt("Ein Zahlenrätsel. Welche Zahl ist gemeint?")
        self.play(FadeIn(t))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Die gesuchte Zahl heisst x. Satz für Satz übersetzen.")
        g1 = formel("x", 44).move_to(V(X - 1.5, 2.1))
        g2 = formel(r"3x", 44).move_to(V(X - 1.5, 2.1))
        g3 = formel(r"3x + 7", 44).move_to(V(X - 1.1, 2.1))
        g4 = formel(r"3x + 7 = 25", 48, color=BLAU).move_to(V(X - 0.5, 2.1))
        self.play(Write(g1))
        self.play(ReplacementTransform(g1, g2))
        self.play(ReplacementTransform(g2, g3))
        self.play(ReplacementTransform(g3, g4))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Lösen. Zuerst auf beiden Seiten minus 7, dann durch 3.")
        o1 = formel(r"|\ -7", 38, color=ROT).move_to(V(X + 2.2, 2.1))
        z1 = formel(r"3x = 18", 48).move_to(V(X, 1.2)).align_to(g4, RIGHT)
        o2 = formel(r"|\ :3", 38, color=ROT).move_to(V(X + 2.2, 1.2))
        z2 = formel(r"x = 6", 48, color=GRUEN).move_to(V(X, 0.3)).align_to(g4, RIGHT).shift(LEFT * 0.23)
        self.play(Write(o1))
        self.play(Write(z1))
        self.play(Write(o2))
        self.play(Write(z2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Probe im Text: 6 mal 3 ist 18, plus 7 ist 25. Stimmt!")
        p = formel(r"6 \cdot 3 + 7 = 25\;\checkmark", 42, color=VIOLETT).move_to(V(X - 0.2, -0.6))
        self.play(Write(p))
        self.pause(2.5)

        # 5
        m = Text("Gesucht = x\nText übersetzen → Gleichung\nlösen → Probe", font_size=28).move_to(V(-3.6, -1.6))
        self.schritt("Merke: Das Gesuchte heisst x. Text übersetzen, Gleichung lösen, Probe machen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
