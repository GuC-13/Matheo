from matheo_stil import *

META = {
    "id": "brueche-addieren-subtrahieren",
    "titel": "Brüche addieren und subtrahieren – zuerst gleichnamig machen",
    "lernziele": ["M2K1-1b-1"],
    "uebungen": ["m2-1b-add", "m2-1b-sub"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Halbe und Drittel sind verschieden grosse Stücke. Erst wenn beide Brüche in gleich grosse Stücke "
                "(gleicher Nenner) zerlegt sind, kann man die Stücke zählen.",
    "merksatz": "Brüche gleichnamig machen, dann die Zähler addieren oder subtrahieren. Der Nenner bleibt.",
}

X0, W, H = -6.3, 4.8, 0.85
YA, YB, YC = 1.7, 0.45, -1.35
S = W / 6


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Brüche addieren und subtrahieren")
        X = 3.4

        # 1 — verschiedene Stücke
        ra, rb = kasten(X0, YA, W, H, randbreite=4), kasten(X0, YB, W, H, randbreite=4)
        fa = kasten(X0, YA, W / 2, H, BLAU, 0.65, randbreite=0)
        fb = kasten(X0, YB, W / 3, H, GELB, 0.75, randbreite=0)
        ta = VGroup(Line(V(X0 + W / 2, YA), V(X0 + W / 2, YA + H), stroke_width=3))
        tb = VGroup(*[Line(V(X0 + W * k / 3, YB), V(X0 + W * k / 3, YB + H), stroke_width=3) for k in (1, 2)])
        la = formel(r"\frac{1}{2}", 40).move_to(V(X0 + W + 0.5, YA + H / 2))
        lb = formel(r"\frac{1}{3}", 40).move_to(V(X0 + W + 0.5, YB + H / 2))
        g1 = formel(r"\frac{1}{2} + \frac{1}{3} = \ ?", 46).move_to(V(X, 2.25))
        self.schritt("1/2 + 1/3: Die Stücke sind verschieden gross. So kann man sie nicht zusammenzählen.")
        self.play(FadeIn(fa, fb), Create(ra), Create(rb), Create(ta), Create(tb))
        self.play(Write(la), Write(lb), Write(g1))
        self.pause(3)

        # 2 — gemeinsamer Nenner
        g2 = formel(r"\text{gemeinsamer Nenner: } 6", 38, color=ROT).move_to(V(X, 1.35))
        self.schritt("Wir brauchen gleich grosse Stücke. 6 ist ein Vielfaches von 2 und von 3.")
        self.play(Write(g2))
        self.pause(2.5)

        # 3 — erweitern
        sa = VGroup(*[kasten(X0 + i * S, YA, S, H, BLAU, 0.65, randbreite=2) for i in range(3)])
        sb = VGroup(*[kasten(X0 + i * S, YB, S, H, GELB, 0.75, randbreite=2) for i in range(2)])
        fein_a = VGroup(*[DashedLine(V(X0 + k * S, YA), V(X0 + k * S, YA + H), stroke_width=2) for k in (4, 5)])
        fein_b = VGroup(*[DashedLine(V(X0 + k * S, YB), V(X0 + k * S, YB + H), stroke_width=2) for k in (3, 5)])
        la2 = formel(r"\frac{3}{6}", 40, color=BLAU).move_to(la)
        lb2 = formel(r"\frac{2}{6}", 40, color="#B07A00").move_to(lb)
        g3 = formel(r"\frac{1}{2} = \frac{3}{6} \qquad \frac{1}{3} = \frac{2}{6}", 38).move_to(V(X, 0.5))
        self.schritt("Erweitern: 1/2 = 3/6 und 1/3 = 2/6. Beide Streifen bestehen jetzt aus Sechsteln.")
        self.remove(fa, fb); self.add(sa, sb, ra, rb, ta, tb)
        self.play(FadeIn(sa), FadeIn(sb), Create(fein_a), Create(fein_b))
        self.play(ReplacementTransform(la, la2), ReplacementTransform(lb, lb2), Write(g3))
        self.pause(3)

        # 4 — zusammenlegen
        rc = kasten(X0, YC, W, H, randbreite=4)
        tc = VGroup(*[Line(V(X0 + k * S, YC), V(X0 + k * S, YC + H), stroke_width=2) for k in range(1, 6)])
        g4 = formel(r"\frac{3}{6} + \frac{2}{6} = \frac{5}{6}", 46).move_to(V(X, -1.05))
        lc = formel(r"\frac{5}{6}", 40).move_to(V(X0 + W + 0.5, YC + H / 2))
        self.schritt("Gleiche Stücke kann man zählen: 3 Sechstel + 2 Sechstel = 5 Sechstel.")
        self.play(Create(rc), Create(tc))
        ka, kb = sa.copy(), sb.copy()
        self.play(ka.animate.shift(V(0, YC - YA)), run_time=1.3)
        self.play(kb.animate.shift(V(3 * S, YC - YB)), run_time=1.3)
        self.play(Write(g4), Write(lc))
        self.merksatz(g4)
        self.pause(3)

        # 5 — subtrahieren
        g5 = formel(r"\frac{1}{2} - \frac{1}{3} = \frac{3}{6} - \frac{2}{6} = \frac{1}{6}", 34).move_to(V(X, -2.5))
        self.schritt("Subtrahieren geht genau gleich: 3 Sechstel − 2 Sechstel = 1 Sechstel.")
        self.play(Write(g5))
        self.pause(3)

        # 6 — Merksatz
        self.schritt("Zuerst gleichnamig machen, dann nur die Zähler verrechnen. Der Nenner bleibt.")
        self.play(Indicate(g3, color=ROT, scale_factor=1.05))
        self.pause(3.5)
