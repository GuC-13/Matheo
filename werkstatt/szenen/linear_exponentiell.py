from matheo_stil import *

META = {
    "id": "linear-exponentiell",
    "titel": "Linear oder exponentiell? Plus gleich viel oder mal gleich viel",
    "lernziele": ["M3K1-1b-1"],
    "uebungen": ["m3-1b-wachstum", "m3-1b-tabelle", "m3-1b-1"],
    "kernidee": "In einer Wertetabelle prüft man die Schritte: Kommt jedes Mal gleich viel dazu, ist das Wachstum linear. "
                "Wird jedes Mal mit demselben Faktor multipliziert, ist es exponentiell – es wird bald viel schneller.",
    "merksatz": "Linear: immer + gleich viel. Exponentiell: immer · gleich viel.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Linear oder exponentiell?")
        A = [2, 4, 6, 8, 10, 12]
        B = [2, 4, 8, 16, 32, 64]

        def zeile(werte, y, farbe):
            return VGroup(*[formel(str(w), 38, color=farbe).move_to(V(-3.6 + 1.3 * i, y)) for i, w in enumerate(werte)])

        # 1
        self.schritt("Zwei Pflanzen wachsen. Wir messen jede Woche die Höhe in cm.")
        kopf = VGroup(*[formel(str(i), 30, color=GRAU).move_to(V(-3.6 + 1.3 * i, 2.6)) for i in range(6)])
        la = VGroup(Text("Woche", font_size=24, color=GRAU).move_to(V(-5.7, 2.6)),
                    Text("A", font_size=30, color=BLAU).move_to(V(-5.7, 1.3)),
                    Text("B", font_size=30, color=ROT).move_to(V(-5.7, -0.4)))
        za, zb = zeile(A, 1.3, BLAU), zeile(B, -0.4, ROT)
        self.play(FadeIn(kopf), FadeIn(la), FadeIn(za), FadeIn(zb))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Bei A kommen jede Woche 2 cm dazu. Immer plus 2: linear.")
        pa = VGroup(*[sprung(za[i].get_top() + UP * 0.1, za[i + 1].get_top() + UP * 0.1, 0.35, BLAU) for i in range(5)])
        ta = VGroup(*[formel("+2", 24, color=BLAU).move_to(V(-2.95 + 1.3 * i, 1.3 + 0.86)) for i in range(5)])
        self.play(LaggedStart(*[Create(p) for p in pa], lag_ratio=0.2), FadeIn(ta))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Bei B verdoppelt sich die Höhe. Immer mal 2: exponentiell.")
        pb = VGroup(*[sprung(zb[i].get_top() + UP * 0.1, zb[i + 1].get_top() + UP * 0.1, 0.35, ROT) for i in range(5)])
        tb = VGroup(*[formel(r"\cdot 2", 24, color=ROT).move_to(V(-2.95 + 1.3 * i, -0.4 + 0.86)) for i in range(5)])
        self.play(LaggedStart(*[Create(p) for p in pb], lag_ratio=0.2), FadeIn(tb))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Nach 10 Wochen: A ist 22 cm, B schon 2048 cm hoch!")
        f = formel(r"A: 22 \text{ cm} \qquad B: 2048 \text{ cm}", 40, color=VIOLETT).move_to(V(0, -1.6))
        self.play(Write(f))
        self.pause(2.0)

        # 5
        m = Text("linear: + gleich viel   exponentiell: · gleich viel", font_size=28).move_to(V(0, -2.5))
        self.schritt("Merke: Linear heisst immer plus gleich viel, exponentiell immer mal gleich viel.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
