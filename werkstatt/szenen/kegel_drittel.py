from matheo_stil import *

META = {
    "id": "kegel-ein-drittel-zylinder",
    "titel": "Volumen des Kegels – ein Drittel vom Zylinder",
    "lernziele": ["M3K5-5a-2"],
    "uebungen": ["m3-5a-kegel", "m2-8-kegel"],
    "kernidee": "Ein Kegel passt genau 3-mal in den Zylinder mit gleicher Grundfläche und gleicher Höhe. "
                "Darum ist sein Volumen ein Drittel des Zylindervolumens.",
    "merksatz": "V Kegel = G · h : 3 = r · r · π · h : 3",
}

R, RY = 1.0, 0.28
UNTEN, H = -2.0, 3.0
KX, ZX = -5.0, -2.0


def ell(x, y, **kw):
    return Ellipse(width=2 * R, height=2 * RY, **kw).move_to(V(x, y))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel passt in einen Kegel?")
        X = 3.2
        kegel = VGroup(ell(KX, UNTEN, color=TINTE, stroke_width=4),
                       Line(V(KX - R, UNTEN), V(KX, UNTEN + H), stroke_width=4), Line(V(KX + R, UNTEN), V(KX, UNTEN + H), stroke_width=4))
        zyl = VGroup(ell(ZX, UNTEN, color=TINTE, stroke_width=4), ell(ZX, UNTEN + H, color=TINTE, stroke_width=4),
                     Line(V(ZX - R, UNTEN), V(ZX - R, UNTEN + H), stroke_width=4), Line(V(ZX + R, UNTEN), V(ZX + R, UNTEN + H), stroke_width=4))
        h = ValueTracker(0.0)

        def wasser():
            y = UNTEN + h.get_value()
            if h.get_value() < 0.01:
                return VMobject()
            k = Rectangle(width=2 * R, height=h.get_value(), stroke_width=0, fill_color=BLAU, fill_opacity=0.45).move_to(V(ZX, UNTEN + h.get_value() / 2))
            return VGroup(ell(ZX, UNTEN, stroke_width=0, fill_color=BLAU, fill_opacity=0.45), k,
                          ell(ZX, y, color=BLAU, stroke_width=2, fill_color=BLAU, fill_opacity=0.6))

        kegel_wasser = Polygon(V(KX - R, UNTEN), V(KX + R, UNTEN), V(KX, UNTEN + H), stroke_width=0, fill_color=BLAU, fill_opacity=0.55)

        # 1
        self.schritt("Ein Kegel und ein Zylinder: gleich grosser Kreis unten, gleich hoch.")
        self.play(Create(kegel), Create(zyl), run_time=1.5)
        gl = DashedLine(V(KX, UNTEN + H), V(ZX + R + 0.3, UNTEN + H), color=GRAU)
        self.play(Create(gl))
        self.pause(2.0)

        # 2 – einmal schütten
        w = always_redraw(wasser)
        self.add(w)
        zaehler = VGroup()

        def schuetten(n):
            self.play(FadeIn(kegel_wasser), run_time=0.5)
            self.play(FadeOut(kegel_wasser, shift=RIGHT * 1.5), h.animate.set_value(H * n / 3), run_time=1.2)
            z = formel(str(n) + r"\times", 34, color=BLAU).move_to(V(ZX + R + 0.6, UNTEN + H * n / 3 - 0.2))
            self.play(FadeIn(z), run_time=0.3)
            zaehler.add(z)

        self.schritt("Wir füllen den Kegel mit Wasser und schütten es in den Zylinder.")
        schuetten(1)
        self.pause(2.0)

        # 3 – zweimal mehr
        self.schritt("Noch einmal … und noch einmal. Jetzt ist der Zylinder genau voll.")
        schuetten(2)
        schuetten(3)
        w.clear_updaters()
        self.pause(2.0)

        # 4 – Drittel
        f1 = formel(r"V_\text{Kegel} = \frac{1}{3} \cdot V_\text{Zylinder}", 42).move_to(V(X, 2.0))
        self.schritt("Der Kegel passt 3-mal in den Zylinder. Er ist also ein Drittel davon.")
        self.play(Write(f1))
        self.pause(2.5)

        # 5 – Formel
        f2 = formel(r"V_\text{Kegel} = r \cdot r \cdot \pi \cdot h : 3", 42).move_to(V(X, 0.8))
        self.schritt("Zylinder: r · r · Pi · h. Für den Kegel am Schluss noch durch 3 teilen.")
        self.play(Write(f2))
        self.pause(2.5)

        # 6 – Beispiel
        b = VGroup(formel(r"r = 3\ \text{cm},\ h = 10\ \text{cm}", 36),
                   formel(r"3 \cdot 3 \cdot 3.14 \cdot 10 : 3 = 94.2\ \text{cm}^3", 36, color=ROT)).arrange(DOWN, buff=0.25).move_to(V(X, -0.8))
        self.schritt("Beispiel: r = 3 cm, h = 10 cm. Ergibt 94.2 cm³.")
        self.play(Write(b[0]))
        self.play(Write(b[1]))
        self.merksatz(f2)
        self.pause(3.5)
