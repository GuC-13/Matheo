from matheo_stil import *

META = {
    "id": "brueche-erweitern-kuerzen",
    "titel": "Erweitern und Kürzen – gleicher Wert, andere Stücke",
    "lernziele": ["M2K1-1a-2"],
    "uebungen": ["bw-erw", "bw-kuerz"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Wird jedes Stück feiner geteilt, verdoppeln sich Zähler und Nenner gleichzeitig – der gefärbte Anteil "
                "bleibt gleich. Erweitern und Kürzen ändern nur die Schreibweise, nicht den Wert.",
    "merksatz": "Erweitern: Zähler und Nenner mit derselben Zahl multiplizieren. Kürzen: beide durch dieselbe Zahl dividieren.",
}

X0, Y0, W, H = -3.6, 1.25, 7.2, 1.3


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Erweitern und Kürzen")
        strich = lambda k, n: Line(V(X0 + W * k / n, Y0), V(X0 + W * k / n, Y0 + H), stroke_width=3)

        # 1 — ein Halbes
        voll = kasten(X0, Y0, W / 2, H, BLAU, 0.6, randbreite=0)
        rahmen = kasten(X0, Y0, W, H, randbreite=4)
        mitte = strich(1, 2)
        b1 = formel(r"\frac{1}{2}", 60).move_to(V(-3.0, -0.1))
        self.schritt("Die Hälfte des Rechtecks ist gefärbt: 1 von 2 Teilen, also 1/2.")
        self.play(Create(rahmen), FadeIn(voll), Create(mitte))
        self.play(Write(b1))
        self.pause(2.5)

        # 2 — Viertel
        v = VGroup(strich(1, 4), strich(3, 4))
        b2 = formel(r"= \frac{2}{4}", 60).next_to(b1, RIGHT, buff=0.35)
        self.schritt("Jedes Stück wird halbiert: Jetzt sind 2 von 4 Teilen gefärbt. Die Fläche bleibt gleich.")
        self.play(Create(v))
        self.play(Write(b2))
        self.pause(2.5)

        # 3 — Achtel = Erweitern
        a = VGroup(*[strich(k, 8) for k in (1, 3, 5, 7)])
        b3 = formel(r"= \frac{4}{8}", 60).next_to(b2, RIGHT, buff=0.35)
        m1 = formel(r"\cdot 2", 40, color=ROT).move_to((b1.get_top() + b2.get_top()) / 2 + V(0.2, 0.25))
        m2 = formel(r"\cdot 2", 40, color=ROT).move_to((b2.get_top() + b3.get_top()) / 2 + V(0.2, 0.25))
        self.schritt("Noch feiner: 4/8. Zähler und Nenner wurden beide mal 2 gerechnet – das ist Erweitern.")
        self.play(Create(a))
        self.play(Write(b3))
        self.play(FadeIn(m1, m2))
        self.pause(3)

        # 4 — Kürzen
        k1 = formel(r"\frac{4}{8} = \frac{1}{2}", 60).move_to(V(3.6, -0.1))
        k2 = formel(r": 4", 40, color=ROT).next_to(k1, UP, buff=0.05)
        self.schritt("Rückwärts heisst es Kürzen: Zähler und Nenner durch dieselbe Zahl teilen.")
        self.play(FadeOut(a), run_time=0.8)
        self.play(FadeOut(v), run_time=0.8)
        self.play(Write(k1), FadeIn(k2))
        self.pause(3)

        # 5 — Beispiel
        bsp = formel(r"\frac{12}{18} = \frac{12 : 6}{18 : 6} = \frac{2}{3}", 50).move_to(V(0, -2.1))
        self.schritt("Beispiel: 12 und 18 sind beide durch 6 teilbar. Gekürzt ist 12/18 = 2/3.")
        self.play(Write(bsp))
        self.pause(3)

        # 6 — Merksatz
        merk = formel(r"\frac{a}{b} = \frac{a \cdot n}{b \cdot n}", 54).move_to(V(0, -2.1))
        self.schritt("Der Wert des Bruchs bleibt gleich – es ändert sich nur, wie fein geteilt ist.")
        self.play(FadeOut(bsp), FadeIn(merk))
        self.merksatz(merk)
        self.pause(3.5)
