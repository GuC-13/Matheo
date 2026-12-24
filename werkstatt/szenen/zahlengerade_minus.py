from matheo_stil import *

META = {
    "id": "zahlengerade-minus",
    "titel": "Rechnen über die Null hinaus – mit der Zahlengeraden",
    "lernziele": ["M1K6-6a-1", "M1K6-6a-2"],
    "uebungen": ["6c-addsub", "6a-kontext", "6a-compare"],
    "kernidee": "Die Zahlengerade geht links von 0 weiter mit den negativen Zahlen. Plus heisst «nach rechts gehen», "
                "minus heisst «nach links gehen» – so kommt man auch unter 0.",
    "merksatz": "Plus: nach rechts gehen. Minus: nach links gehen. Links von 0 liegen die negativen Zahlen.",
}

E = 0.9                       # Abstand zwischen zwei ganzen Zahlen
Y = 0.0                       # Höhe der Zahlengeraden
x = lambda n: n * E


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Rechnen mit der Zahlengeraden")
        linie = Arrow(V(-6.6, Y), V(6.7, Y), buff=0, stroke_width=4, color=TINTE, tip_length=0.25)
        striche = VGroup(*[Line(V(x(n), Y - 0.12), V(x(n), Y + 0.12), stroke_width=3) for n in range(-7, 8)])
        zahlen = VGroup(*[formel(("-" if n < 0 else "") + str(abs(n)), 28, color=(ROT if n < 0 else TINTE)).move_to(V(x(n), Y - 0.45))
                          for n in range(-7, 8)])
        zahlen[7].set_color(BLAU)
        minus_bereich = Text("negative Zahlen", font_size=24, color=ROT).move_to(V(x(-4), Y - 1.05))
        plus_bereich = Text("positive Zahlen", font_size=24).move_to(V(x(4), Y - 1.05))

        # 1
        self.schritt("Die Zahlengerade geht nach links weiter. Unter 0 kommen die negativen Zahlen.")
        self.play(GrowArrow(linie), Create(striche), run_time=1.2)
        self.play(FadeIn(zahlen[7:]), FadeIn(plus_bereich))
        self.play(LaggedStart(*[FadeIn(z) for z in reversed(zahlen[:7])], lag_ratio=0.2), FadeIn(minus_bereich), run_time=1.6)
        self.pause(2.5)

        # 2 – 3 − 5: Start
        r1 = formel("3 - 5 = ", 46).move_to(V(-1.0, 2.2))
        self.schritt("Rechnung 3 − 5. Wir starten bei 3.")
        self.play(FadeOut(minus_bereich), FadeOut(plus_bereich))
        self.play(Write(r1))
        figur = Dot(V(x(3), Y), radius=0.14, color=BLAU)
        self.play(FadeIn(figur, scale=2))
        self.pause(2.0)

        # 3 – 5 Schritte nach links
        self.schritt("Minus heisst: nach links gehen. Wir machen 5 Schritte nach links.")
        boegen = VGroup()
        for i in range(5):
            von, nach = V(x(3 - i), Y + 0.12), V(x(2 - i), Y + 0.12)
            b = sprung(von, nach, hoch=True, farbe=ROT)
            n = formel(str(i + 1), 26, color=ROT).move_to(V((x(3 - i) + x(2 - i)) / 2, Y + 0.75))
            self.play(Create(b), FadeIn(n), figur.animate.move_to(V(x(2 - i), Y)), run_time=0.6)
            boegen.add(b, n)
        self.pause(2.0)

        # 4 – Ergebnis
        e1 = formel("-2", 46, color=ROT).next_to(r1, RIGHT, buff=0.2)
        self.schritt("Wir landen bei −2. Also: 3 − 5 = −2.")
        self.play(Indicate(zahlen[5], color=ROT, scale_factor=1.6))
        self.play(TransformFromCopy(zahlen[5], e1))
        self.pause(2.5)

        # 5 – −2 + 6
        r2 = formel("-2 + 6 = ", 46).move_to(V(-1.0, -1.75))
        self.schritt("Plus heisst: nach rechts gehen. −2 + 6: von −2 aus 6 Schritte nach rechts.")
        self.play(FadeOut(boegen), Write(r2))
        for i in range(6):
            von, nach = V(x(-2 + i), Y + 0.12), V(x(-1 + i), Y + 0.12)
            b = sprung(von, nach, hoch=True, farbe=GRUEN)
            self.play(Create(b), figur.animate.move_to(V(x(-1 + i), Y)), run_time=0.45)
            boegen.add(b)
        self.pause(1.5)

        # 6 – Ergebnis 2
        e2 = formel("4", 46, color=GRUEN).next_to(r2, RIGHT, buff=0.2)
        self.schritt("Wir landen bei 4. Also: −2 + 6 = 4.")
        self.play(Indicate(zahlen[11], color=GRUEN, scale_factor=1.6))
        self.play(TransformFromCopy(zahlen[11], e2))
        self.pause(2.0)

        # 7 – Merksatz
        regel = VGroup(Text("+  nach rechts", font_size=30, color=GRUEN), Text("−  nach links", font_size=30, color=ROT)) \
            .arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(V(4.3, 2.0))
        self.schritt("Merke: Plus geht nach rechts, minus geht nach links – auch über die 0 hinaus.")
        self.play(FadeIn(regel))
        self.merksatz(regel)
        self.pause(3.5)
