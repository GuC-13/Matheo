from matheo_stil import *

META = {
    "id": "winkelhalbierende-zwei-geraden",
    "titel": "Winkelhalbierende von zwei sich schneidenden Geraden",
    "lernziele": ["M1K1-1c-4"],
    "uebungen": ["1c-konstruktion"],
    "kernidee": "Zwei Geraden, die sich schneiden, bilden vier Winkel. Halbiert man zwei Nachbarwinkel, "
                "erhält man zwei Winkelhalbierende. Sie stehen immer senkrecht aufeinander.",
    "merksatz": "Zwei Geraden haben zwei Winkelhalbierende. Sie stehen senkrecht aufeinander.",
}

S = V(-3.2, -0.1)


def richtung(grad):
    a = grad * DEGREES
    return V(np.cos(a), np.sin(a))


D1, D2 = richtung(15), richtung(75)
W1, W2 = richtung(45), richtung(135)
R = 1.4


def bogen_punkt(P, Q, rr):
    ang = np.arctan2(*(Q - P)[1::-1])
    return Arc(radius=rr, start_angle=ang - 0.25, angle=0.5, arc_center=P, color=GRAU, stroke_width=3)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zwei Geraden – zwei Winkelhalbierende")
        X = 3.4
        g = Line(S - 3.0 * D1, S + 3.0 * D1, color=TINTE, stroke_width=4)
        h = Line(S - 2.7 * D2, S + 2.7 * D2, color=TINTE, stroke_width=4)
        lg = formel("g", 36).move_to(S + 3.0 * D1 + V(0.25, -0.25))
        lh = formel("h", 36).move_to(S + 2.7 * D2 + V(0.3, 0))

        # 1
        self.schritt("Die Geraden g und h schneiden sich im Punkt S. Es entstehen vier Winkel.")
        self.play(Create(g), Create(h), Write(lg), Write(lh))
        self.play(FadeIn(punkt(S, TINTE, 0.08)), Write(formel("S", 34).move_to(S + V(0.1, -0.45))))
        self.pause(2.0)

        # 2
        P1, P2, P3 = S + R * D1, S + R * D2, S - R * D1
        self.schritt("Schritt 1: Zirkel in S einstechen und einen Kreis zeichnen. Er trifft g und h.")
        k = Circle(R, color=GRAU, stroke_width=3).move_to(S)
        self.play(Create(k), run_time=1.5)
        self.play(*[FadeIn(punkt(p, VIOLETT, 0.08)) for p in (P1, P2, P3)])
        self.pause(1.5)

        # 3
        Q = S + 2.3 * W1
        rr = np.linalg.norm(Q - P1)
        self.schritt("Schritt 2: Von zwei Nachbarpunkten aus gleich grosse Bögen. Linie durch S und den Kreuzpunkt.")
        self.play(Create(bogen_punkt(P1, Q, rr)), Create(bogen_punkt(P2, Q, rr)))
        w1 = Line(S - 2.8 * W1, S + 2.8 * W1, color=ROT, stroke_width=4)
        self.play(Create(w1))
        self.play(Create(winkelbogen(S, P1, Q, 0.8, GELB)), Create(winkelbogen(S, Q, P2, 0.95, GELB)))
        self.pause(2.0)

        # 4
        Q2 = S + 2.3 * W2
        rr2 = np.linalg.norm(Q2 - P2)
        self.schritt("Schritt 3: Dasselbe beim Nachbarwinkel. So entsteht die zweite Winkelhalbierende.")
        self.play(Create(bogen_punkt(P2, Q2, rr2)), Create(bogen_punkt(P3, Q2, rr2)))
        w2 = Line(S - 2.6 * W2, S + 2.6 * W2, color=BLAU, stroke_width=4)
        self.play(Create(w2))
        self.pause(1.5)

        # 5
        self.schritt("Die beiden Winkelhalbierenden bilden immer einen rechten Winkel.")
        self.play(Create(rechter_winkel(S, S + W1, S + W2, 0.32, GRUEN, 4)))
        t = Text("halber Winkel + halber\nNachbarwinkel = 90°", font_size=26).move_to(V(X, 0.4))
        self.play(FadeIn(t))
        self.pause(2.5)

        # 6
        m = Text("Zwei Geraden →\nzwei Winkelhalbierende,\nsenkrecht zueinander", font_size=28).move_to(V(X, -1.5))
        self.schritt("Merke: Zwei Geraden haben zwei Winkelhalbierende. Sie stehen senkrecht aufeinander.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
