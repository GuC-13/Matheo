from matheo_stil import *

META = {
    "id": "pyramide-volumen-drittel",
    "titel": "Volumen der Pyramide – ein Drittel vom Prisma",
    "lernziele": ["M2K4-4c-3"],
    "uebungen": ["m2-4c-1", "m2-4c-fehlend"],
    "kernidee": "Eine Pyramide passt genau 3-mal in das Prisma mit gleicher Grundfläche und gleicher Höhe. "
                "Darum ist ihr Volumen G · h : 3.",
    "merksatz": "V Pyramide = G · h : 3",
}

UNTEN, H = -2.1, 3.0
TX, TY = 0.55, 0.45        # Tiefe im Schrägbild
PX, QX = -5.0, -2.0
GOLD = "#C2850C"
SAND = "#E0B860"


def boden(x):
    return [V(x - 1, UNTEN), V(x + 1, UNTEN), V(x + 1 + TX, UNTEN + TY), V(x - 1 + TX, UNTEN + TY)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel passt in eine Pyramide?")
        X = 3.4
        b = boden(PX)
        spitze = V(PX + TX / 2, UNTEN + H)
        pyr = VGroup(Polygon(*b, color=TINTE, stroke_width=3),
                     *[Line(e, spitze, stroke_width=3 if i < 3 else 2, color=TINTE if i < 3 else GRAU) for i, e in enumerate(b)])
        q = boden(QX)
        quader = VGroup(Polygon(*q, color=TINTE, stroke_width=3), Polygon(*[e + V(0, H) for e in q], color=TINTE, stroke_width=3),
                        *[Line(e, e + V(0, H), color=TINTE, stroke_width=3) for e in q])
        h = ValueTracker(0.0)

        def sand():
            s = h.get_value()
            if s < 0.01:
                return VMobject()
            return Polygon(q[0], q[1], q[2], q[2] + V(0, s), q[3] + V(0, s), q[0] + V(0, s),
                           stroke_width=0, fill_color=SAND, fill_opacity=0.75)

        pyr_sand = Polygon(b[0], b[1], b[2], spitze, stroke_width=0, fill_color=SAND, fill_opacity=0.8)

        # 1
        self.schritt("Eine Pyramide und ein Prisma: gleiche Grundfläche, gleich hoch.")
        self.play(Create(pyr), Create(quader), run_time=1.5)
        self.play(Create(DashedLine(spitze, V(QX + 1 + TX + 0.3, UNTEN + H), color=GRAU)))
        self.pause(2.0)

        w = always_redraw(sand)
        self.add(w)

        def schuetten(n):
            self.play(FadeIn(pyr_sand), run_time=0.5)
            self.play(FadeOut(pyr_sand, shift=RIGHT * 1.5), h.animate.set_value(H * n / 3), run_time=1.2)
            z = formel(str(n) + r"\times", 34, color=GOLD).move_to(V(QX + 1 + TX + 0.55, UNTEN + TY + H * n / 3 - 0.2))
            self.play(FadeIn(z), run_time=0.3)

        # 2
        self.schritt("Wir füllen die Pyramide mit Sand und schütten ihn ins Prisma.")
        schuetten(1)
        self.pause(2.0)

        # 3
        self.schritt("Noch einmal … und noch einmal. Jetzt ist das Prisma genau voll.")
        schuetten(2)
        schuetten(3)
        w.clear_updaters()
        self.pause(2.0)

        # 4
        f1 = formel(r"V_\text{Pyramide} = \frac{1}{3} \cdot V_\text{Prisma}", 40).move_to(V(X, 2.0))
        self.schritt("Die Pyramide passt 3-mal ins Prisma. Sie ist also ein Drittel davon.")
        self.play(Write(f1))
        self.pause(2.5)

        # 5
        f2 = formel(r"V = G \cdot h : 3", 48).move_to(V(X, 0.8))
        self.schritt("Prisma: Grundfläche mal Höhe. Für die Pyramide am Schluss noch durch 3 teilen.")
        self.play(Write(f2))
        self.pause(2.5)

        # 6
        bsp = VGroup(formel(r"G = 6 \cdot 6 = 36\ \text{cm}^2,\ h = 5\ \text{cm}", 34),
                     formel(r"V = 36 \cdot 5 : 3 = 60\ \text{cm}^3", 38, color=GOLD)).arrange(DOWN, buff=0.3).move_to(V(X, -0.7))
        self.schritt("Beispiel: Quadrat 6 cm mal 6 cm, Höhe 5 cm. V = 36 · 5 : 3 = 60 cm³.")
        self.play(Write(bsp[0]))
        self.play(Write(bsp[1]))
        self.merksatz(f2)
        self.pause(3.5)
