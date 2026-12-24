from matheo_stil import *

META = {
    "id": "steigung-prozent",
    "titel": "Steigungszahl in Prozent – das Steigungsdreieck",
    "lernziele": ["M2K9-9b-1", "M2K9-9b-2"],
    "uebungen": ["m2-9b-1", "m2-9b-hoehe"],
    "kernidee": "Steigungszahl = Höhenunterschied : horizontale Länge, meist in Prozent. 12 % heisst: auf 100 m "
                "horizontal geht es 12 m hinauf. 100 % entspricht 45°; steilere Strecken haben über 100 %.",
    "merksatz": "Steigungszahl = Höhenunterschied : horizontale Länge.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Steigung in Prozent")
        X = 3.2
        A = V(-6.0, -1.6)
        K = 0.05
        B = A + V(100 * K, 0)
        C = A + V(100 * K, 12 * K * 2.5)

        # 1
        self.schritt("Auf dem Verkehrsschild steht 12 %. Was bedeutet das?")
        schild = VGroup(Triangle(color=ROT, stroke_width=8).scale(0.75), Text("12 %", font_size=18)).move_to(V(X + 2.4, 1.9))
        schild[1].move_to(schild[0].get_center() + V(0, -0.22))
        self.play(FadeIn(schild))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Steigungsdreieck: 100 m horizontal (waagrecht), dabei 12 m hinauf.")
        strasse = Line(A, C, color=TINTE, stroke_width=6)
        w = Line(A, B, color=BLAU, stroke_width=4)
        h = Line(B, C, color=ROT, stroke_width=4)
        self.play(Create(strasse))
        self.play(Create(w), Create(h), Create(rechter_winkel(B, A, C, 0.22)))
        self.play(Write(Text("100 m", font_size=24, color=BLAU).next_to(w, DOWN, 0.15)),
                  Write(Text("12 m", font_size=24, color=ROT).next_to(h, RIGHT, 0.15)))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Höhenunterschied durch horizontale Länge: 12 : 100 = 0.12 = 12 %.")
        f = formel(r"\frac{12}{100} = 0.12 = 12\,\%", 46, color=GRUEN).move_to(V(-3.0, 1.6))
        self.play(Write(f))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: 100 % heisst 45°. Noch steiler ist über 100 %, z. B. 150 %.")
        f2 = formel(r"\frac{150}{100} = 150\,\%", 42, color=VIOLETT).move_to(V(X, 0.85))
        g = VGroup(Line(V(X - 0.8, -0.9), V(X, -0.9), color=BLAU, stroke_width=4),
                   Line(V(X, -0.9), V(X, 0.3), color=ROT, stroke_width=4),
                   Line(V(X - 0.8, -0.9), V(X, 0.3), color=TINTE, stroke_width=5)).shift(LEFT * 0.0 + DOWN * 0.2)
        self.play(Write(f2), Create(g))
        self.pause(2.0)

        # 5
        m = Text("Steigungszahl =\nHöhenunterschied : horizontale Länge", font_size=26).move_to(V(X, -2.0))
        self.schritt("Merke: Steigungszahl = Höhenunterschied durch horizontale Länge.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
