from matheo_stil import *

META = {
    "id": "zylinder-volumen",
    "titel": "Volumen des Zylinders – Kreisscheiben stapeln",
    "lernziele": ["M2K8-8-1"],
    "uebungen": ["m2-8-vol", "m2-8-fehlend"],
    "kernidee": "Ein Zylinder ist ein Stapel aus Kreisscheiben. Wie beim Prisma gilt: Volumen = Grundfläche mal Höhe, "
                "nur ist die Grundfläche ein Kreis (r · r · π).",
    "merksatz": "V = r · r · π · h = r² · π · h. Ist d gegeben: zuerst r = d : 2.",
}

CX, R, RY = -3.6, 1.6, 0.42
UNTEN, OBEN = -1.95, 1.35


def ellipse(y, **kw):
    return Ellipse(width=2 * R, height=2 * RY, **kw).move_to(V(CX, y))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie viel passt in einen Zylinder?")
        X = 3.2
        vorne = Arc(radius=1, start_angle=PI, angle=PI, color=TINTE, stroke_width=4).stretch(R, 0).stretch(RY, 1).move_to(V(CX, UNTEN - RY / 2))
        hinten = DashedVMobject(Arc(radius=1, start_angle=0, angle=PI, color=GRAU, stroke_width=3).stretch(R, 0).stretch(RY, 1)
                                .move_to(V(CX, UNTEN + RY / 2)), num_dashes=14)
        seiten = VGroup(Line(V(CX - R, UNTEN), V(CX - R, OBEN), stroke_width=4), Line(V(CX + R, UNTEN), V(CX + R, OBEN), stroke_width=4))
        deckel = ellipse(OBEN, color=TINTE, stroke_width=4)

        # 1
        self.schritt("Ein Zylinder ist wie eine Dose. Unten und oben ist ein Kreis.")
        self.play(Create(vorne), Create(hinten), Create(seiten), Create(deckel), run_time=1.6)
        self.pause(2.0)

        # 2 – Grundfläche
        boden = ellipse(UNTEN, color=TINTE, stroke_width=0, fill_color=GELB, fill_opacity=0.7)
        r_linie = Line(V(CX, UNTEN), V(CX + R, UNTEN), color=ROT, stroke_width=5)
        r_lbl = formel("r", 34, color=ROT).move_to(V(CX + R / 2, UNTEN - 0.22))
        r_linie.set_z_index(20); r_lbl.set_z_index(20)
        g = formel(r"G = r \cdot r \cdot \pi", 46).move_to(V(X, 2.1))
        self.schritt("Die Grundfläche G ist ein Kreis. Kreisfläche = r mal r mal Pi.")
        self.play(FadeIn(boden), Create(r_linie), FadeIn(r_lbl))
        self.play(Write(g))
        self.pause(2.5)

        # 3 – Scheiben
        self.schritt("Wir stapeln Kreisscheiben, alle so gross wie G, bis ganz nach oben.")
        for k in range(1, 7):
            sch = ellipse(UNTEN, color=TINTE, stroke_width=2, fill_color=GELB, fill_opacity=0.3)
            self.add(sch)
            self.play(sch.animate.move_to(V(CX, UNTEN + (OBEN - UNTEN) * k / 6)), run_time=0.4)
        h_pfeil = DoubleArrow(V(CX + R + 0.4, UNTEN), V(CX + R + 0.4, OBEN), buff=0, color=VIOLETT, stroke_width=4, tip_length=0.2)
        h_lbl = formel("h", 36, color=VIOLETT).next_to(h_pfeil, RIGHT, buff=0.12)
        self.play(GrowFromCenter(h_pfeil), FadeIn(h_lbl))
        self.pause(2.0)

        # 4 – Formel
        v = formel(r"V = r \cdot r \cdot \pi \cdot h", 50).move_to(V(X, 1.0))
        self.schritt("Volumen = Grundfläche mal Höhe. Also: V = r · r · Pi · h.")
        self.play(TransformFromCopy(VGroup(g, h_lbl), v))
        self.pause(2.5)

        # 5 – Beispiel
        b1 = formel(r"r = 2\ \text{cm},\ \ h = 5\ \text{cm}", 38).move_to(V(X, -0.2))
        b2 = formel(r"V = 2 \cdot 2 \cdot 3.14 \cdot 5", 38).move_to(V(X, -1.0))
        b3 = formel(r"V = 62.8\ \text{cm}^3", 44, color=ROT).move_to(V(X, -1.85))
        self.schritt("Beispiel: r = 2 cm, h = 5 cm. Rechne 2 · 2 · 3.14 · 5 = 62.8 cm³.")
        self.play(Write(b1))
        self.play(Write(b2))
        self.play(Write(b3))
        self.pause(2.5)

        # 6
        self.schritt("Tipp: Steht der Durchmesser d da, zuerst halbieren. Der Radius ist r = d : 2.")
        self.merksatz(v)
        self.pause(3.5)
