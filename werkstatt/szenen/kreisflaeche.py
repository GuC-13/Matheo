from matheo_stil import *

META = {
    "id": "kreisflaeche-pizza",
    "titel": "Fläche des Kreises – Pizzastücke zum Rechteck legen",
    "lernziele": ["M2K6-6a-3"],
    "uebungen": ["m2-6a-a", "m2-6a-r-von-a"],
    "kernidee": "Schneidet man den Kreis in viele Stücke und legt sie abwechselnd nebeneinander, entsteht fast ein Rechteck: "
                "r hoch und einen halben Umfang (π · r) lang. Also A = r · r · π.",
    "merksatz": "A = r · r · π",
}

GOLD = "#C2850C"
R = 1.5
M = V(-4.6, 0.5)
N = 12
W = TAU / N
C = 2 * R * np.sin(W / 2)
X0, YB = -5.9, -2.0


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie gross ist ein Kreis?")
        X = 3.7
        st = []
        for i in range(N):
            st.append(Sector(radius=R, start_angle=i * W, angle=W, arc_center=M, fill_color=BLAU if i < N // 2 else GRUEN,
                             fill_opacity=0.65, stroke_color=TINTE, stroke_width=2))
        rad = Line(M, M + V(R, 0), color=ROT, stroke_width=4)
        lr = formel("r", 34, color=ROT).move_to(M + V(R / 2, -0.25))

        # 1
        self.schritt("Ein Kreis mit Radius r. Wie gross ist seine Fläche?")
        self.play(FadeIn(VGroup(*st)))
        self.play(Create(rad), Write(lr))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Wir schneiden den Kreis in 12 gleiche Stücke – wie eine Pizza.")
        self.play(FadeOut(rad), FadeOut(lr))
        self.play(*[s.animate.shift(0.12 * V(np.cos((i + 0.5) * W), np.sin((i + 0.5) * W))) for i, s in enumerate(st)])
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Die Stücke abwechselnd verkehrt herum nebeneinanderlegen.")
        anim = []
        for i, s in enumerate(st):
            mitte = (i + 0.5) * W
            if i < N // 2:            # Spitze unten
                ziel_w, spitze = PI / 2, V(X0 + C / 2 + i * C, YB)
            else:                     # Spitze oben
                j = i - N // 2
                ziel_w, spitze = -PI / 2, V(X0 + C + j * C, YB + R * np.cos(W / 2))
            mitte_jetzt = s.get_arc_center()
            anim.append(s.animate.rotate(ziel_w - mitte, about_point=mitte_jetzt).shift(spitze - mitte_jetzt))
        self.play(LaggedStart(*anim, lag_ratio=0.12), run_time=4.0)
        self.pause(1.5)

        # 4
        hoehe = formel("r", 36, color=ROT).move_to(V(X0 - 0.3, YB + R / 2))
        breite = formel(r"\pi \cdot r", 36, color=ROT).move_to(V(X0 + 3 * C + C / 2, YB + R + 0.35))
        self.schritt("Fast ein Rechteck! Es ist r hoch und einen halben Kreisumfang lang: Pi · r.")
        self.play(Write(hoehe), Write(breite))
        self.pause(3.0)

        # 5
        f = formel(r"A = r \cdot r \cdot \pi", 52).move_to(V(X, 1.6))
        b = formel(r"r = 3\ \text{cm}: \ 3 \cdot 3 \cdot 3.14 \approx 28.3\ \text{cm}^2", 36, color=GOLD).move_to(V(X - 0.2, 0.3))
        self.schritt("Fläche = Länge mal Breite = r · r · Pi. Beispiel r = 3 cm: etwa 28.3 cm².")
        self.play(Write(f))
        self.play(Write(b))
        self.pause(3.0)

        # 6
        self.schritt("Merke: Kreisfläche = r · r · Pi. Zuerst r mal r rechnen, dann mal Pi.")
        self.merksatz(f)
        self.pause(3.5)
