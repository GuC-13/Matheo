from matheo_stil import *

META = {
    "id": "dreieck-flaeche-halbes-rechteck",
    "titel": "Flächeninhalt des Dreiecks – das halbe Rechteck",
    "lernziele": ["M1K7-7c-4"],
    "uebungen": ["7c-flaeche"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Um jedes Dreieck passt ein Rechteck mit Grundseite g und Höhe h. "
                "Die Höhe teilt es in zwei Teile, und in jedem Teil füllt das Dreieck genau die Hälfte.",
    "merksatz": "Dreieck: A = g · h : 2 (h steht senkrecht auf g).",
}

G, H = 5.2, 3.0
AX, AY = -6.0, -1.3
FX = AX + 1.9             # Fusspunkt der Höhe


def V(x, y):
    return np.array([x, y, 0.0])


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Flächeninhalt des Dreiecks")
        a, b, c = (AX, AY), (AX + G, AY), (FX, AY + H)
        f, tl, tr = (FX, AY), (AX, AY + H), (AX + G, AY + H)

        # 1 — Dreieck mit g und h
        d = flaeche([a, b, c], BLAU, 0.5, randbreite=4)
        hoehe = DashedLine(V(*c), V(*f), color=ROT, stroke_width=4)
        rw = Square(0.25, color=ROT, stroke_width=3).move_to(V(FX + 0.125, AY + 0.125))
        lg = formel("g", 44).move_to(V(AX + G / 2, AY - 0.4))
        lh = formel("h", 44, color=ROT).move_to(V(FX + 0.3, AY + H * 0.55))
        self.schritt("Ein Dreieck mit Grundseite g und Höhe h. Die Höhe steht senkrecht auf g.")
        self.play(DrawBorderThenFill(d), run_time=1.2)
        self.play(Write(lg))
        self.play(Create(hoehe), Create(rw), Write(lh))
        self.pause(2.5)

        # 2 — Rechteck darum
        r = Polygon(V(*a), V(*b), V(*tr), V(*tl), color=TINTE, stroke_width=4)
        fr = formel(r"A_{\text{Rechteck}} = g \cdot h", 46).move_to([3.4, 1.6, 0])
        self.schritt("Wir legen ein Rechteck um das Dreieck: g breit und h hoch.")
        self.play(Create(r), run_time=1.5)
        self.play(Write(fr))
        self.pause(2.5)

        # 3 — die Höhe teilt das Rechteck
        teil_l = flaeche([a, f, c, tl], GELB, 0.0, rand=GELB, randbreite=7)
        teil_r = flaeche([f, b, tr, c], GRUEN, 0.0, rand=GRUEN, randbreite=7)
        self.schritt("Die Höhe teilt das Rechteck in zwei kleinere Rechtecke.")
        self.play(Create(teil_l), run_time=1)
        self.play(Create(teil_r), run_time=1)
        self.pause(2)

        # 4 — jedes Teil ist halb gefüllt
        rest_l = flaeche([a, c, tl], GELB, 0.7, randbreite=2)
        rest_r = flaeche([b, c, tr], GRUEN, 0.65, randbreite=2)
        self.schritt("In jedem Teil ist die leere Ecke genau so gross wie das Dreiecksstück.")
        self.play(FadeOut(teil_l, teil_r), FadeIn(rest_l), FadeIn(rest_r))
        self.pause(1)
        kl, kr = rest_l.copy(), rest_r.copy()
        self.play(Rotate(kl, PI, about_point=(V(*a) + V(*c)) / 2), run_time=1.8)
        self.play(Rotate(kr, PI, about_point=(V(*b) + V(*c)) / 2), run_time=1.8)
        self.pause(2)

        # 5 — Formel
        fd = formel(r"A_{\text{Dreieck}} = \frac{g \cdot h}{2}", 54).move_to([3.4, -0.2, 0])
        self.schritt("Das Dreieck ist also halb so gross wie das Rechteck.")
        self.play(FadeOut(kl, kr))
        self.play(TransformFromCopy(fr, fd))
        self.merksatz(fd)
        self.pause(2.5)

        # 6 — Beispiel
        bsp = formel(r"A = \frac{6 \cdot 4}{2} = 12\ \text{cm}^2", 42).move_to([3.4, -2.0, 0])
        self.schritt("Beispiel: g = 6 cm und h = 4 cm ergeben 12 cm².")
        self.play(Write(bsp))
        self.pause(3.5)
