from matheo_stil import *

META = {
    "id": "punkt-vor-strich",
    "titel": "Punkt vor Strich – und Klammern zuerst",
    "lernziele": ["M1K2-2a-2"],
    "uebungen": ["2a-reihenfolge", "2a-klammer"],
    "kernidee": "In einem Term rechnet man zuerst die Klammern, dann Mal und Durch (Punktrechnungen), "
                "zuletzt Plus und Minus (Strichrechnungen).",
    "merksatz": "1. Klammern  2. Punkt (· :)  3. Strich (+ −)",
}

GOLD = "#C2850C"


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Was rechnet man zuerst?")
        XL = -2.6
        t = MathTex("3", "+", "4", r"\cdot", "5", font_size=64).move_to(V(XL, 1.9))
        regel = VGroup(Text("1. Klammern ( )", font_size=30), Text("2. Punkt  ·  :", font_size=30, color=BLAU),
                       Text("3. Strich  +  −", font_size=30, color=GRUEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(V(4.4, 0.6))

        # 1
        falsch = formel(r"= 7 \cdot 5 = 35", 54, color=ROT).next_to(t, RIGHT, buff=0.25)
        self.schritt("Wie viel gibt 3 + 4 · 5? Von links nach rechts gerechnet gibt es 35. Das ist falsch!")
        self.play(Write(t))
        self.play(Write(falsch))
        strich = streichen(falsch)
        self.play(Create(strich))
        self.pause(2.5)

        # 2
        self.schritt("Die Regel heisst: Punkt vor Strich. Mal und durch zuerst, plus und minus danach.")
        self.play(FadeOut(falsch), FadeOut(strich))
        self.play(FadeIn(regel[1]), FadeIn(regel[2]))
        self.pause(2.5)

        # 3
        k = SurroundingRectangle(VGroup(t[2], t[3], t[4]), color=BLAU, buff=0.12, corner_radius=0.1)
        z1 = MathTex("3", "+", "20", font_size=64).move_to(V(XL, 0.6))
        z1[2].set_color(BLAU)
        self.schritt("Schritt 1: Zuerst die Punktrechnung: 4 · 5 = 20.")
        self.play(Create(k))
        self.play(TransformFromCopy(VGroup(t[0], t[1]), VGroup(z1[0], z1[1])), TransformFromCopy(VGroup(t[2], t[3], t[4]), z1[2]))
        self.pause(2.5)

        # 4
        z2 = formel("= 23", 64, color=GRUEN).next_to(z1, RIGHT, buff=0.3)
        self.schritt("Schritt 2: Dann die Strichrechnung: 3 + 20 = 23.")
        self.play(Write(z2))
        self.pause(2.5)

        # 5
        kl = formel(r"(3 + 4) \cdot 5 = 7 \cdot 5 = 35", 54, color=GOLD).move_to(V(XL, -1.0))
        self.schritt("Mit Klammern ist es anders: Klammern rechnet man zuerst. (3 + 4) · 5 = 35.")
        self.play(FadeIn(regel[0]))
        self.play(Write(kl))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Zuerst Klammern, dann Punkt (mal, durch), dann Strich (plus, minus).")
        self.merksatz(regel)
        self.pause(3.5)
