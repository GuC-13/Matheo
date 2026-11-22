from matheo_stil import *

META = {
    "id": "uhrwinkel",
    "titel": "Winkel der Uhrzeiger – 6° pro Minute",
    "lernziele": ["M2K3-3c-5"],
    "uebungen": ["m2-3c-uhr"],
    "kernidee": "Der Minutenzeiger dreht in 60 Minuten einmal ganz herum: 360° : 60 = 6° pro Minute. Der Stundenzeiger "
                "braucht dafür 12 Stunden: 30° pro Stunde, also 0,5° pro Minute.",
    "merksatz": "Minutenzeiger: 6° pro Minute. Stundenzeiger: 30° pro Stunde.",
}

M = V(-3.6, 0.0)
R = 2.2


def pos(grad, r):
    a = PI / 2 - grad * DEGREES
    return M + r * V(np.cos(a), np.sin(a))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Winkel der Uhrzeiger")
        X = 3.2
        zb = Circle(R, color=TINTE, stroke_width=5).move_to(M)
        striche = VGroup(*[Line(pos(30 * i, R - 0.25), pos(30 * i, R), color=TINTE, stroke_width=4) for i in range(12)])
        zahlen = VGroup(*[Text(str(12 if i == 0 else i), font_size=24).move_to(pos(30 * i, R - 0.55)) for i in range(12)])
        minute = Line(M, pos(0, R - 0.35), color=BLAU, stroke_width=6)

        # 1
        self.schritt("Der Minutenzeiger dreht in 60 Minuten einmal ganz herum: 360°.")
        self.play(Create(zb), Create(striche), FadeIn(zahlen), Create(minute), FadeIn(punkt(M, TINTE, 0.08)))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: 360° geteilt durch 60 Minuten gibt 6° pro Minute.")
        f1 = formel(r"360^\circ : 60 = 6^\circ \text{ pro min}", 42, color=BLAU).move_to(V(X, 2.0))
        self.play(Write(f1))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: In 20 Minuten dreht er 20 · 6° = 120°.")
        sek = Sector(radius=1.2, start_angle=PI / 2, angle=-120 * DEGREES, arc_center=M, color=BLAU, fill_opacity=0.3, stroke_width=0)
        self.play(Rotate(minute, -120 * DEGREES, about_point=M), FadeIn(sek), run_time=2.0)
        f2 = formel(r"20 \cdot 6^\circ = 120^\circ", 42).move_to(V(X, 1.1))
        self.play(Write(f2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Der Stundenzeiger ist langsamer: 360° in 12 Stunden, also 30° pro Stunde.")
        f3 = formel(r"360^\circ : 12 = 30^\circ \text{ pro h}", 42, color=ROT).move_to(V(X, 0.0))
        stunde = Line(M, pos(0, R - 0.9), color=ROT, stroke_width=8)
        self.play(Create(stunde))
        self.play(Rotate(stunde, -30 * DEGREES, about_point=M), run_time=1.5)
        self.play(Write(f3))
        self.pause(2.0)

        # 5
        m = Text("Minutenzeiger: 6° pro Minute\nStundenzeiger: 30° pro Stunde", font_size=28).move_to(V(X, -1.6))
        self.schritt("Merke: Der Minutenzeiger dreht 6° pro Minute, der Stundenzeiger 30° pro Stunde.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
