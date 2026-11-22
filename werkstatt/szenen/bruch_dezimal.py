from matheo_stil import *

META = {
    "id": "bruch-in-dezimalzahl",
    "titel": "Brüche in Dezimalzahlen umwandeln – auch negative",
    "lernziele": ["M2K1-1a-4"],
    "uebungen": ["m2-1a-fdp", "bw-b2d"],
    "kernidee": "Ein Bruchstrich ist ein Geteiltzeichen: 3/4 = 3 : 4 = 0,75. Das Minus bleibt einfach vorne. "
                "Als Dezimalzahlen lassen sich Brüche leicht auf dem Zahlenstrahl ordnen.",
    "merksatz": "Bruchstrich = geteilt: Zähler : Nenner.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Bruch → Dezimalzahl")
        X = 3.0

        # 1
        self.schritt("Der Bruchstrich bedeutet «geteilt durch».")
        f1 = MathTex(r"\frac{3}{4} = 3 : 4 = 0{,}75", font_size=54, color=BLAU).move_to(V(-2.6, 2.0))
        self.play(Write(f1), run_time=2.0)
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Bei einem negativen Bruch bleibt das Minus einfach vorne.")
        f2 = MathTex(r"-\frac{2}{5} = -(2 : 5) = -0{,}4", font_size=54, color=ROT).move_to(V(-2.6, 0.75))
        self.play(Write(f2), run_time=2.0)
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Manchmal hört die Division nie auf. Bei einem Drittel wiederholt sich die 3.")
        f3 = MathTex(r"\frac{1}{3} = 1 : 3 = 0{,}333\ldots = 0{,}\overline{3}", font_size=50, color=GRUEN).move_to(V(-2.0, -0.55))
        self.play(Write(f3), run_time=2.0)
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Als Dezimalzahlen kann man sie leicht auf dem Zahlenstrahl ordnen.")
        nl = NumberLine(x_range=[-1, 1, 0.1], length=11, color=TINTE, stroke_width=3,
                        numbers_with_elongated_ticks=[-1, 0, 1]).move_to(V(0, -2.0))
        zl = VGroup(*[formel(t, 26).next_to(nl.n2p(v), DOWN, 0.2) for v, t in ((-1, "-1"), (0, "0"), (1, "1"))])
        self.play(Create(nl), FadeIn(zl))
        for v, f, t in ((-0.4, ROT, r"-\tfrac{2}{5}"), (1 / 3, GRUEN, r"\tfrac{1}{3}"), (0.75, BLAU, r"\tfrac{3}{4}")):
            self.play(FadeIn(punkt(nl.n2p(v), f, 0.1)), Write(MathTex(t, font_size=34, color=f).next_to(nl.n2p(v), UP, 0.2)))
        self.pause(2.5)

        # 5
        m = Text("Bruchstrich = geteilt:\nZähler : Nenner", font_size=28).move_to(V(X + 1.2, 1.4))
        self.schritt("Merke: Der Bruchstrich heisst geteilt. Zähler durch Nenner rechnen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
