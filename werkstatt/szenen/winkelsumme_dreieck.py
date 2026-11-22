from matheo_stil import *

META = {
    "id": "winkelsumme-dreieck",
    "titel": "Winkelsumme im Dreieck – immer 180°",
    "lernziele": ["M1K7-7c-1"],
    "uebungen": ["7c-1", "bw-winkel-2"],
    "kernidee": "Schneidet man die drei Ecken eines Dreiecks ab und legt sie an einem Punkt nebeneinander, "
                "ergeben sie eine gerade Linie – einen gestreckten Winkel von 180°.",
    "merksatz": "α + β + γ = 180°",
}

A, B = V(-5.6, -1.6), V(-0.8, -1.6)
_x = 4.8 * np.tan(50 * DEGREES) / (np.tan(60 * DEGREES) + np.tan(50 * DEGREES))
C = A + V(_x, _x * np.tan(60 * DEGREES))
T = V(3.4, -0.4)                       # Punkt, an dem die Ecken zusammenkommen
RS = 0.75
GOLD = "#C2850C"


def richtung(p, q):
    d = q - p
    return np.arctan2(d[1], d[0])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die drei Winkel im Dreieck")
        dr = Polygon(A, B, C, color=TINTE, stroke_width=4)
        lab = VGroup(formel("A", 34).move_to(A + V(-0.3, -0.25)), formel("B", 34).move_to(B + V(0.3, -0.25)),
                     formel("C", 34).move_to(C + V(0, 0.35)))
        # Sektoren (Startwinkel, Grösse) an den Ecken
        sa = Sector(radius=RS, start_angle=0, angle=60 * DEGREES, arc_center=A, fill_color=ROT, fill_opacity=0.7, stroke_width=0)
        sb = Sector(radius=RS, start_angle=PI - 50 * DEGREES, angle=50 * DEGREES, arc_center=B, fill_color=BLAU, fill_opacity=0.7, stroke_width=0)
        sc = Sector(radius=RS, start_angle=richtung(C, A), angle=70 * DEGREES, arc_center=C, fill_color=GRUEN, fill_opacity=0.7, stroke_width=0)
        ga = formel(r"\alpha", 34, color=ROT).move_to(winkelmitte(A, B, C, 1.05))
        gb = formel(r"\beta", 34, color=BLAU).move_to(winkelmitte(B, A, C, 1.05))
        gc = formel(r"\gamma", 34, color=GRUEN).move_to(winkelmitte(C, A, B, 1.05))

        # 1
        self.schritt("Jedes Dreieck hat drei Winkel: einen bei A, einen bei B und einen bei C.")
        self.play(Create(dr), Write(lab))
        self.play(FadeIn(sa), FadeIn(sb), FadeIn(sc), Write(ga), Write(gb), Write(gc))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Wir schneiden die drei Ecken ab – wie bei einem Papierdreieck.")
        ka, kb, kc = sa.copy(), sb.copy(), sc.copy()
        self.add(ka, kb, kc)
        self.play(ka.animate.shift(V(-0.25, -0.2)), kb.animate.shift(V(0.25, -0.2)), kc.animate.shift(V(0, 0.25)))
        self.pause(1.5)

        # 3 – an T zusammenlegen: Ecke A links (180°−60° … 180°), Ecke C in der Mitte, Ecke B rechts (0 … 50°)
        self.schritt("Schritt 2: Wir legen die drei Ecken an einem Punkt nebeneinander.")
        self.play(ka.animate.rotate(PI - 60 * DEGREES, about_point=ka.get_arc_center()).move_arc_center_to(T), run_time=1.5)
        self.play(kb.animate.rotate(-(PI - 50 * DEGREES), about_point=kb.get_arc_center()).move_arc_center_to(T), run_time=1.5)
        drehc = 50 * DEGREES - richtung(C, A)
        self.play(kc.animate.rotate(drehc, about_point=kc.get_arc_center()).move_arc_center_to(T), run_time=1.5)
        self.pause(1.5)

        # 4
        gerade = Line(T + V(-2.0, 0), T + V(2.0, 0), stroke_width=4)
        g180 = formel(r"180^\circ", 40).move_to(T + V(0, -0.45))
        self.schritt("Zusammen bilden sie eine gerade Linie. Das ist ein gestreckter Winkel: 180°.")
        self.play(Create(gerade))
        self.play(Write(g180))
        self.pause(2.5)

        # 5
        bsp = formel(r"60^\circ + 50^\circ + 70^\circ = 180^\circ", 40, color=GOLD).move_to(V(3.4, 1.9))
        self.schritt("Hier: 60° + 50° + 70° = 180°. Das klappt bei jedem Dreieck.")
        self.play(Write(bsp))
        self.pause(2.5)

        # 6
        f = formel(r"\alpha + \beta + \gamma = 180^\circ", 46).move_to(V(3.4, 1.0))
        self.schritt("Merke: Die drei Winkel im Dreieck geben zusammen immer 180°.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
