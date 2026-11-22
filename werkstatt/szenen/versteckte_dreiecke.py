from matheo_stil import *

META = {
    "id": "pythagoras-versteckte-dreiecke",
    "titel": "Diagonale und Höhe – das versteckte rechtwinklige Dreieck",
    "lernziele": ["M2K2-2a-5"],
    "uebungen": ["m2-2a-spezial", "m2-2d-1"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "In Rechteck, Quadrat und gleichseitigem Dreieck steckt ein rechtwinkliges Dreieck. "
                "Wer es findet und die Hypotenuse erkennt, kann Diagonale oder Höhe berechnen.",
    "merksatz": "Zuerst das rechtwinklige Dreieck suchen: Wo ist der rechte Winkel, welche Seite ist die Hypotenuse?",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Das versteckte rechtwinklige Dreieck")
        YB = -0.4                      # Grundlinie der Figuren
        YF = -1.5                      # erste Formelzeile

        # Rechteck (links)
        r0 = V(-6.3, YB)
        ra, rb = 3.2, 2.0
        rp = [r0, r0 + V(ra, 0), r0 + V(ra, rb), r0 + V(0, rb)]
        rechteck = Polygon(*rp, color=TINTE, stroke_width=4)
        # Quadrat (Mitte)
        q0 = V(-1.2, YB)
        qa = 2.4
        qp = [q0, q0 + V(qa, 0), q0 + V(qa, qa), q0 + V(0, qa)]
        quadrat = Polygon(*qp, color=TINTE, stroke_width=4)
        # gleichseitiges Dreieck (rechts)
        t0 = V(3.3, YB)
        ta = 2.9
        th = ta * np.sqrt(3) / 2
        tp = [t0, t0 + V(ta, 0), t0 + V(ta / 2, th)]
        tf = t0 + V(ta / 2, 0)
        dreieck = Polygon(*tp, color=TINTE, stroke_width=4)

        self.schritt("Pythagoras braucht ein rechtwinkliges Dreieck. Oft ist es in der Figur versteckt.")
        self.play(Create(rechteck), Create(quadrat), Create(dreieck), run_time=1.8)
        self.pause(2.5)

        # 2 — Rechteck
        rd = flaeche([rp[0], rp[1], rp[2]], BLAU, 0.5)
        rdiag = Line(rp[0], rp[2], color=ROT, stroke_width=6)
        rl = [formel("a", 36).next_to(rechteck, DOWN, buff=0.12),
              formel("b", 36).next_to(rechteck, RIGHT, buff=0.12),
              formel("d", 36, color=ROT).move_to((rp[0] + rp[2]) / 2 + V(-0.25, 0.3))]
        rf = formel(r"d = \sqrt{a^2 + b^2}", 36).move_to([r0[0] + ra / 2, YF, 0])
        self.schritt("Rechteck: Die Diagonale d ist die Hypotenuse, die Seiten a und b sind die Katheten.")
        self.play(FadeIn(rd), Create(rdiag), Create(rechter_winkel(rp[1], rp[0], rp[2], 0.25)))
        self.play(*[Write(m) for m in rl])
        self.play(Write(rf))
        self.pause(2.5)

        # 3 — Quadrat
        qd = flaeche([qp[0], qp[1], qp[2]], GRUEN, 0.5)
        qdiag = Line(qp[0], qp[2], color=ROT, stroke_width=6)
        ql = [formel("a", 36).next_to(quadrat, DOWN, buff=0.12),
              formel("a", 36).next_to(quadrat, RIGHT, buff=0.12),
              formel("d", 36, color=ROT).move_to((qp[0] + qp[2]) / 2 + V(-0.25, 0.3))]
        qf1 = formel(r"d = \sqrt{a^2 + a^2}", 36).move_to([q0[0] + qa / 2, YF, 0])
        qf2 = formel(r"d = a \cdot \sqrt{2}", 36).move_to([q0[0] + qa / 2, YF - 0.75, 0])
        self.schritt("Quadrat: Beide Katheten sind a. Die Diagonale ist darum a · √2.")
        self.play(FadeIn(qd), Create(qdiag), Create(rechter_winkel(qp[1], qp[0], qp[2], 0.25)))
        self.play(*[Write(m) for m in ql])
        self.play(Write(qf1))
        self.play(Write(qf2))
        self.pause(2.5)

        # 4 — gleichseitiges Dreieck: Höhe
        hoehe = Line(tf, tp[2], color=ROT, stroke_width=6)
        td = flaeche([tf, tp[1], tp[2]], GELB, 0.6)
        tl = [formel("h", 36, color=ROT).move_to((tf + tp[2]) / 2 + V(-0.25, 0)),
              formel("a", 36).move_to((tp[1] + tp[2]) / 2 + V(0.3, 0.15)),
              formel(r"\tfrac{a}{2}", 36).move_to((tf + tp[1]) / 2 + V(0, -0.4))]
        self.schritt("Gleichseitiges Dreieck: Die Höhe h halbiert die Grundseite.")
        self.play(Create(hoehe), Write(tl[0]))
        self.play(FadeIn(td), Create(rechter_winkel(tf, tp[1], tp[2], 0.25)), Write(tl[1]), Write(tl[2]))
        self.add(hoehe)
        self.pause(2.5)

        # 5 — hier ist a die Hypotenuse
        tf1 = formel(r"h = \sqrt{a^2 - \left(\tfrac{a}{2}\right)^2}", 36).move_to([t0[0] + ta / 2, YF - 0.1, 0])
        tf2 = formel(r"h = \tfrac{a}{2} \cdot \sqrt{3}", 36).move_to([t0[0] + ta / 2, YF - 1.0, 0])
        self.schritt("Achtung: Hier ist a die Hypotenuse. Gesucht ist eine Kathete – also subtrahieren.")
        self.play(Indicate(tl[1], color=ROT, scale_factor=1.6))
        self.play(Write(tf1))
        self.play(Write(tf2))
        self.pause(3)

        # 6 — Schluss
        self.schritt("Immer zuerst fragen: Wo ist der rechte Winkel? Welche Seite ist die Hypotenuse?")
        self.play(Indicate(rdiag, color=ROT), Indicate(qdiag, color=ROT), Indicate(VGroup(tl[1]), color=ROT, scale_factor=1.6))
        self.pause(3.5)
