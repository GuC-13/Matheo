from matheo_stil import *

META = {
    "id": "steigung-naeherung",
    "titel": "Kleine Steigungen: Wegstrecke statt horizontaler Länge",
    "lernziele": ["M2K9-9b-3"],
    "uebungen": ["m2-9b-1", "m2-9b-hoehe"],
    "kernidee": "Bei kleinen Steigungen ist die schräge Wegstrecke fast gleich lang wie die horizontale Länge. "
                "Man darf darum näherungsweise mit der Wegstrecke rechnen. Mit Pythagoras sieht man: Der Fehler ist winzig.",
    "merksatz": "Kleine Steigung: Wegstrecke ≈ horizontale Länge.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Kleine Steigungen schätzen")
        X = 3.2
        A, B = V(-6.0, -1.2), V(-0.5, -1.2)
        C = B + V(0, 0.6)

        # 1
        self.schritt("Eine Strasse ist 1000 m lang und steigt 30 m. Wie steil ist sie?")
        weg = Line(A, C, color=TINTE, stroke_width=6)
        self.play(Create(weg))
        self.play(Write(Text("Weg: 1000 m", font_size=24).move_to((A + C) / 2 + V(-0.2, 0.4))),
                  Create(Line(B, C, color=ROT, stroke_width=4)), Write(Text("30 m", font_size=24, color=ROT).next_to(C, RIGHT, 0.15).shift(DOWN * 0.3)))
        self.play(Create(DashedLine(A, B, color=BLAU, stroke_width=3)))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Kleine Steigung: Die horizontale Länge ist fast gleich lang wie der Weg.")
        f1 = formel(r"\text{horizontal} \approx 1000 \text{ m}", 42, color=BLAU).move_to(V(-3.0, 1.6))
        self.play(Write(f1))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: Also: 30 : 1000 = 0.03 = 3 %.")
        f2 = formel(r"30 : 1000 = 3\,\%", 46, color=GRUEN).move_to(V(-3.0, 0.6))
        self.play(Write(f2))
        self.pause(1.5)

        # 4
        self.schritt("Schritt 3: Kontrolle mit Pythagoras: horizontal 999.55 m – immer noch 3.0 %.")
        f3 = formel(r"\sqrt{1000^2 - 30^2} \approx 999.55", 40).move_to(V(X, 1.6))
        f4 = formel(r"30 : 999.55 \approx 3.0\,\%", 40, color=VIOLETT).move_to(V(X, 0.7))
        self.play(Write(f3))
        self.play(Write(f4))
        self.pause(2.5)

        # 5
        m = Text("Kleine Steigung:\nWegstrecke ≈ horizontale Länge", font_size=26).move_to(V(X + 0.55, -1.7))
        self.schritt("Merke: Bei kleinen Steigungen darf man mit der Wegstrecke rechnen.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
