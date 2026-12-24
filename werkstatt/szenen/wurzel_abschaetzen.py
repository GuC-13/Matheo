from matheo_stil import *

META = {
    "id": "wurzeln-abschaetzen",
    "titel": "Wurzeln ohne Taschenrechner abschätzen",
    "lernziele": ["M2K1-1c-4", "M2K1-1c-3"],
    "uebungen": ["m2-1c-root", "m2-1b-wurzel"],
    "kernidee": "Für √50 sucht man die Quadratzahlen links und rechts: 49 = 7² und 64 = 8². Also liegt √50 zwischen "
                "7 und 8 – sehr nahe bei 7. Mit dem Taschenrechner kontrollieren: √50 ≈ 7.07.",
    "merksatz": "Nächste Quadratzahlen suchen: √49 = 7 < √50 < √64 = 8.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wurzeln abschätzen")
        X = 3.4

        # 1
        self.schritt("Wie gross ist die Wurzel aus 50? Ohne Taschenrechner schätzen wir.")
        f = formel(r"\sqrt{50} = \;?", 60).move_to(V(-3.4, 2.0))
        self.play(Write(f))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Die Quadratzahlen aufschreiben: 36, 49, 64, 81 …")
        q = VGroup(*[formel(r"%d^2 = %d" % (n, n * n), 40, color=(GRUEN if n in (7, 8) else TINTE)) for n in (6, 7, 8, 9)]
                   ).arrange(DOWN, buff=0.25).move_to(V(X, 1.2))
        self.play(LaggedStart(*[Write(z) for z in q], lag_ratio=0.4))
        self.pause(1.5)

        # 3
        self.schritt("Schritt 2: 50 liegt zwischen 49 und 64. Also liegt die Wurzel zwischen 7 und 8.")
        u = formel(r"\sqrt{49} < \sqrt{50} < \sqrt{64}", 46).move_to(V(-3.0, 0.8))
        u2 = formel(r"7 < \sqrt{50} < 8", 50, color=BLAU).move_to(V(-3.0, -0.1))
        self.play(Write(u))
        self.play(Write(u2))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: 50 ist ganz nahe bei 49. Darum ist die Wurzel nur wenig grösser als 7.")
        nl = NumberLine(x_range=[6, 9, 0.5], length=9, color=TINTE, stroke_width=3).move_to(V(-0.9, -1.45))
        zl = VGroup(*[formel(str(n), 28).next_to(nl.n2p(n), DOWN, 0.28) for n in (6, 7, 8, 9)])
        self.play(Create(nl), FadeIn(zl))
        p = nl.n2p(7.07)
        self.play(FadeIn(punkt(p, ROT, 0.11)), Write(formel(r"\sqrt{50}", 34, color=ROT).next_to(p, UP, 0.2)))
        self.pause(1.5)
        self.play(Write(Text("Taschenrechner: 7.07", font_size=26, color=ROT).move_to(V(X + 0.2, -0.6))))
        self.pause(2.0)

        # 5
        m = Text("Nächste Quadratzahlen suchen:\n7 < √50 < 8", font_size=28).move_to(V(-3.2, -2.55))
        m.move_to(V(X, 1.2))
        self.schritt("Merke: Die Quadratzahlen links und rechts suchen. Dazwischen liegt die Wurzel.")
        self.play(FadeOut(q))
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
