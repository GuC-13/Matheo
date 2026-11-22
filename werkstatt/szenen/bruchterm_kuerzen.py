from matheo_stil import *

META = {
    "id": "bruchterm-kuerzen",
    "titel": "Bruchterme kürzen – erst faktorisieren",
    "lernziele": ["M3K3-3b-4"],
    "uebungen": ["m3-3b-3", "m3-3b-4"],
    "kernidee": "Kürzen darf man nur Faktoren, nie einzelne Summanden. Darum zerlegt man Zähler und Nenner zuerst in "
                "Produkte (ausklammern, binomische Formel). Dann streicht man gleiche Faktoren oben und unten.",
    "merksatz": "Aus Summen kürzen nur die Dummen: zuerst faktorisieren, dann kürzen.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Bruchterme kürzen")
        X = 3.4

        # 1
        self.schritt("Wie kann man diesen Bruch vereinfachen?")
        b = MathTex(r"\frac{x^2 - 9}{2x + 6}", font_size=64).move_to(V(-4.2, 1.4))
        self.play(Write(b))
        self.pause(1.5)

        # 2
        self.schritt("Achtung: x oder 9 einfach wegstreichen ist falsch! Das sind Summanden.")
        falsch = Text("Summanden nicht kürzen!", font_size=28, color=ROT).move_to(V(X, 2.0))
        self.play(FadeIn(falsch))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 1: Zähler mit der 3. binomischen Formel zerlegen: (x + 3)(x − 3).")
        b2 = MathTex(r"= \frac{(x+3)(x-3)}{2x+6}", font_size=56).next_to(b, RIGHT, 0.3)
        self.play(FadeOut(falsch), Write(b2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 2: Im Nenner 2 ausklammern: 2(x + 3).")
        b3 = MathTex(r"= \frac{(x+3)(x-3)}{2(x+3)}", font_size=56).move_to(V(-2.6, -0.4))
        self.play(Write(b3))
        self.pause(1.5)

        # 5
        self.schritt("Schritt 3: Jetzt ist (x + 3) oben und unten ein Faktor. Wegkürzen!")
        z = b3[0]
        s1 = Line(z[2:7].get_corner(DL), z[2:7].get_corner(UR), color=ROT, stroke_width=5)
        s2 = Line(z[-6:-1].get_corner(DL), z[-6:-1].get_corner(UR), color=ROT, stroke_width=5)
        self.play(Create(s1), Create(s2))
        e = MathTex(r"= \frac{x-3}{2}", font_size=60, color=GRUEN).next_to(b3, RIGHT, 0.4)
        self.play(Write(e))
        self.pause(2.0)

        # 6
        m = Text("zuerst faktorisieren,\ndann gleiche Faktoren kürzen", font_size=28).move_to(V(0, -2.2))
        self.schritt("Merke: Zuerst Zähler und Nenner faktorisieren, dann gleiche Faktoren kürzen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
