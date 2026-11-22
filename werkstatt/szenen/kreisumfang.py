from matheo_stil import *

META = {
    "id": "kreisumfang-abrollen",
    "titel": "Der Kreisumfang – ein Rad abrollen",
    "lernziele": ["M2K6-6a-1"],
    "uebungen": ["m2-6a-u", "m2-6a-r-von-u"],
    "kernidee": "Rollt man einen Kreis einmal ab, wird sein Rand zur Strecke. Sie ist etwas mehr als 3 Durchmesser lang – "
                "genau π-mal (π ≈ 3.14).",
    "merksatz": "u = π · d = 2 · π · r   (π ≈ 3.14)",
}

R = 0.8
D_ = 2 * R
BODEN = -0.9
X0 = -5.6


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie lang ist der Rand eines Kreises?")
        X = 3.9
        boden = Line(V(-6.6, BODEN), V(0.8, BODEN), color=GRAU, stroke_width=3)
        t = ValueTracker(0)

        def mitte():
            return V(X0 + t.get_value() * PI * D_, BODEN + R)

        def rad():
            th = t.get_value() * TAU
            c = mitte()
            grau = Circle(radius=R, color=GRAU, stroke_width=3).move_to(c)
            rot = Arc(radius=R, start_angle=-PI / 2, angle=max(TAU - th, 0.001), arc_center=c, color=ROT, stroke_width=6)
            marke = Dot(c + R * V(-np.sin(th), -np.cos(th)), radius=0.08, color=ROT)
            return VGroup(grau, rot, Dot(c, radius=0.05, color=TINTE), marke)

        def strecke():
            return Line(V(X0, BODEN), V(X0 + t.get_value() * PI * D_ + 0.001, BODEN), color=ROT, stroke_width=6)

        # 1
        kreis = rad()
        d_linie = Line(V(X0 - R, BODEN + R), V(X0 + R, BODEN + R), color=BLAU, stroke_width=4)
        d_lbl = formel("d", 34, color=BLAU).move_to(V(X0, BODEN + R + 0.3))
        self.schritt("Der rote Rand des Kreises heisst Umfang u. Quer durch die Mitte: Durchmesser d.")
        self.play(Create(boden), Create(kreis), run_time=1.2)
        self.play(Create(d_linie), FadeIn(d_lbl))
        self.pause(2.5)

        # 2 – abrollen
        self.schritt("Wir rollen den Kreis genau einmal ab. Sein Rand legt sich als Strecke auf den Boden.")
        self.play(FadeOut(d_linie), FadeOut(d_lbl))
        self.remove(kreis)
        k = always_redraw(rad)
        s = always_redraw(strecke)
        self.add(s, k)
        self.play(t.animate.set_value(1), run_time=4, rate_func=linear)
        k.clear_updaters(); s.clear_updaters()
        u_lbl = formel("u", 36, color=ROT).move_to(V(X0 + PI * D_ / 2, BODEN - 0.35))
        self.play(FadeIn(u_lbl))
        self.pause(2.0)

        # 3 – mit d messen
        self.schritt("Jetzt messen wir mit dem Durchmesser: 1-mal, 2-mal, 3-mal … und noch ein Stückchen.")
        stuecke = VGroup()
        for i in range(3):
            l = Line(V(X0 + i * D_, BODEN - 0.85), V(X0 + (i + 1) * D_, BODEN - 0.85), color=BLAU, stroke_width=8)
            l.add(Line(V(X0 + i * D_, BODEN - 0.97), V(X0 + i * D_, BODEN - 0.73), color=TINTE, stroke_width=3))
            n = formel(str(i + 1) + "d", 30, color=BLAU).move_to(V(X0 + (i + 0.5) * D_, BODEN - 1.25))
            self.play(Create(l), FadeIn(n), run_time=0.7)
            stuecke.add(l, n)
        rest = Line(V(X0 + 3 * D_, BODEN - 0.85), V(X0 + PI * D_, BODEN - 0.85), color=GELB, stroke_width=8)
        self.play(Create(rest))
        self.pause(2.5)

        # 4 – π
        f = formel(r"u = \pi \cdot d", 60).move_to(V(X, 1.9))
        pi = formel(r"\pi \approx 3.14", 44).move_to(V(X, 0.9))
        self.schritt("Der Umfang ist immer etwa 3.14-mal so lang wie der Durchmesser. Die Zahl heisst Pi.")
        self.play(Write(f))
        self.play(Write(pi))
        self.pause(2.5)

        # 5 – Beispiel
        b = VGroup(formel(r"d = 10\ \text{cm}", 36), formel(r"u \approx 3.14 \cdot 10 = 31.4\ \text{cm}", 36)) \
            .arrange(DOWN, buff=0.2).move_to(V(X, -0.35))
        self.schritt("Beispiel: Ein Teller mit d = 10 cm hat einen Rand von etwa 31.4 cm.")
        self.play(Write(b))
        self.pause(2.5)

        # 6
        f2 = formel(r"u = 2 \cdot \pi \cdot r", 48).move_to(V(X, -1.75))
        self.schritt("Kennst du nur den Radius r? Der Durchmesser ist 2 · r. Also: u = 2 mal Pi mal r.")
        self.play(Write(f2))
        self.merksatz(f)
        self.merksatz(f2)
        self.pause(3.5)
