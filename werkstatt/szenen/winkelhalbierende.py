from matheo_stil import *

META = {
    "id": "winkelhalbierende-konstruieren",
    "titel": "Winkelhalbierende – mit Zirkel und Lineal",
    "lernziele": ["M1K1-1c-3"],
    "uebungen": ["1c-konstruktion"],
    "kernidee": "Bogen um den Scheitel schneidet beide Schenkel. Um diese zwei Punkte gleich grosse Bögen schlagen. "
                "Die Gerade vom Scheitel durch den Kreuzungspunkt teilt den Winkel in zwei gleiche Hälften.",
    "merksatz": "Bogen um S, dann zwei gleiche Bögen um die Schnittpunkte. Scheitel mit dem Kreuzungspunkt verbinden.",
}

S = V(-5.6, -1.9)
W = 64 * DEGREES
E1, E2 = V(1, 0), V(np.cos(W), np.sin(W))
R1, R2 = 2.0, 1.7
P1, P2 = S + R1 * E1, S + R1 * E2
EH = V(np.cos(W / 2), np.sin(W / 2))
# Q auf der Halbierenden mit |Q - P1| = R2
_c = np.cos(W / 2)
T = R1 * _c + np.sqrt((R1 * _c) ** 2 - (R1 ** 2 - R2 ** 2))
Q = S + T * EH


def bogen_um(z, ziel, farbe):
    w = np.arctan2(*(ziel - z)[1::-1])
    return Arc(R2, w - 0.4, 0.8, arc_center=z, color=farbe, stroke_width=4)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Winkelhalbierende")
        X = 3.4
        s1 = Line(S, S + 5.2 * E1, stroke_width=5)
        s2 = Line(S, S + 4.9 * E2, stroke_width=5)
        bo = winkelbogen(S, S + E1, S + E2, 0.7, ROT)
        wl = formel(r"64^\circ", 34, color=ROT).move_to(winkelmitte(S, S + E1, S + E2, 1.15))
        ls = formel("S", 40).move_to(S + V(-0.35, -0.2))

        # 1
        self.schritt("Dieser Winkel hat 64°. Wir wollen ihn genau in zwei gleiche Hälften teilen.")
        self.play(Create(s1), Create(s2), Write(ls))
        self.play(Create(bo), Write(wl))
        self.pause(2.5)

        # 2
        self.schritt("Schritt 1: Zirkel im Scheitel S einstechen. Ein Bogen schneidet beide Schenkel.")
        self.play(FadeOut(bo), FadeOut(wl))
        b1 = Arc(R1, -0.2, W + 0.4, arc_center=S, color=VIOLETT, stroke_width=4)
        self.play(Create(b1), run_time=1.3)
        self.play(FadeIn(punkt(P1, VIOLETT, 0.09)), FadeIn(punkt(P2, VIOLETT, 0.09)))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: In beiden Schnittpunkten einstechen. Zwei gleich grosse Bögen, die sich kreuzen.")
        self.play(Create(bogen_um(P1, Q, GRUEN)))
        self.play(Create(bogen_um(P2, Q, GRUEN)))
        self.play(FadeIn(punkt(Q, ROT, 0.09)))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Den Scheitel S mit dem Kreuzungspunkt verbinden. Fertig!")
        h = Line(S, S + 5.4 * EH, color=ROT, stroke_width=5)
        self.play(Create(h))
        self.pause(2.0)

        # 5
        self.schritt("Jetzt sind beide Hälften gleich gross: 64° : 2 = 32°.")
        a1 = winkelbogen(S, S + E1, S + EH, 1.0, BLAU)
        a2 = winkelbogen(S, S + EH, S + E2, 1.2, GRUEN)
        t1 = formel(r"32^\circ", 30, color=BLAU).move_to(winkelmitte(S, S + E1, S + EH, 1.55))
        t2 = formel(r"32^\circ", 30, color=GRUEN).move_to(winkelmitte(S, S + EH, S + E2, 1.75))
        self.play(Create(a1), Write(t1))
        self.play(Create(a2), Write(t2))
        r = formel(r"64^\circ : 2 = 32^\circ", 48).move_to(V(X, 0.6))
        self.play(Write(r))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Bogen um S, dann zwei gleiche Bögen. S mit dem Kreuzungspunkt verbinden.")
        self.merksatz(r, ROT)
        self.pause(3.5)
