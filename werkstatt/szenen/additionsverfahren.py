from matheo_stil import *

META = {
    "id": "additionsverfahren",
    "titel": "Additionsverfahren – eine Variable fällt weg",
    "lernziele": ["M3K7-7b-4"],
    "uebungen": ["m3-7b-1", "m3-7b-text"],
    "kernidee": "Zählt man zwei Gleichungen zusammen (links plus links, rechts plus rechts), kann eine Variable wegfallen. "
                "Dann bleibt eine Gleichung mit nur einer Variablen.",
    "merksatz": "Gleichungen addieren, sodass eine Variable wegfällt.",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zwei Gleichungen addieren")
        X = 0.0
        e1 = MathTex("x", "+", "y", "=", "10", font_size=56).move_to(V(-2.0, 1.8))
        e2 = MathTex("x", "-", "y", "=", "4", font_size=56).move_to(V(-2.0, 0.9))
        e2.align_to(e1, RIGHT)
        txt = Text("Zwei Zahlen: Summe 10, Unterschied 4", font_size=28, color=GRAU).move_to(V(2.8, 2.6))

        # 1
        self.schritt("Zwei Zahlen: zusammen 10, ihr Unterschied ist 4. Welche Zahlen sind es?")
        self.play(FadeIn(txt))
        self.play(Write(e1))
        self.play(Write(e2))
        self.pause(2.5)

        # 2
        strich = Line(V(-4.0, 0.4), V(-0.1, 0.4), stroke_width=3)
        plus = formel("+", 56).move_to(V(-4.4, 1.35))
        self.schritt("Schritt 1: Die Gleichungen zusammenzählen: links plus links, rechts plus rechts.")
        self.play(Write(plus), Create(strich))
        self.pause(2.0)

        # 3
        weg = VGroup(streichen(e1[2]), streichen(e2[2]))
        s = MathTex("2x", "=", "14", font_size=56).move_to(V(-2.0, -0.1))
        s.align_to(e1, RIGHT)
        self.schritt("+y und −y heben sich auf. Es bleibt: 2x = 14.")
        self.play(e1[2].animate.set_color(ROT), e2[2].animate.set_color(ROT), e2[1].animate.set_color(ROT), e1[1].animate.set_color(ROT))
        self.play(Create(weg))
        self.play(Write(s))
        self.pause(2.5)

        # 4
        x = formel(r"x = 14 : 2 = 7", 52, color=BLAU).move_to(V(3.2, 0.9))
        self.schritt("Schritt 2: Durch 2 teilen: x = 7.")
        self.play(Write(x))
        self.pause(2.0)

        # 5
        y = formel(r"7 + y = 10 \ \Rightarrow \ y = 3", 52, color=GRUEN).move_to(V(3.2, -0.1))
        p = formel(r"\text{Probe: } 7 - 3 = 4\ \checkmark", 44, color=GOLD).move_to(V(3.2, -1.1))
        self.schritt("Schritt 3: x = 7 einsetzen: 7 + y = 10, also y = 3. Probe: 7 − 3 = 4.")
        self.play(Write(y))
        self.play(Write(p))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Gleichungen so addieren, dass eine Variable wegfällt.")
        self.merksatz(VGroup(x, y))
        self.pause(3.5)
