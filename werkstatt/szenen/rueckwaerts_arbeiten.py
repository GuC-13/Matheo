from matheo_stil import *

META = {
    "id": "rueckwaerts-arbeiten",
    "titel": "Rückwärts arbeiten – vom Ende zum Anfang",
    "lernziele": ["M3K6-6b-2", "M3K6-6b-3"],
    "uebungen": [],
    "kernidee": "Kennt man das Ende einer Geschichte und alle Schritte, rechnet man vom Ende her rückwärts: "
                "jeden Schritt in umgekehrter Reihenfolge umkehren (minus → plus, durch → mal). Am Schluss vorwärts prüfen.",
    "merksatz": "Hinten beginnen, jeden Schritt umkehren, am Schluss vorwärts prüfen.",
}

GOLD = "#C2850C"
XS = [-4.6, 0.0, 4.6]
YV, YR = 1.5, -0.5


def box(t, x, y, farbe=TINTE):
    r = RoundedRectangle(width=1.6, height=0.9, corner_radius=0.15, color=farbe, stroke_width=3).move_to(V(x, y))
    return VGroup(r, formel(t, 42, color=farbe).move_to(V(x, y)))


def pfeil(i, y, text, farbe, rueck=False):
    a, b = V(XS[i] + 0.95, y), V(XS[i + 1] - 0.95, y)
    if rueck:
        a, b = b, a
    p = Arrow(a, b, buff=0, stroke_width=4, color=farbe, tip_length=0.22)
    return VGroup(p, formel(text, 36, color=farbe).next_to(p, UP, buff=0.12))


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Rückwärts arbeiten")
        b0, b1, b2 = box("?", XS[0], YV), box("?", XS[1], YV), box(r"6\ \text{Fr.}", XS[2], YV, ROT)
        p1, p2 = pfeil(0, YV, r"\text{Hälfte} : 2", BLAU), pfeil(1, YV, r"-4\ \text{Fr.}", BLAU)

        # 1
        self.schritt("Du hast Geld im Sparschwein. Wie viel war es am Anfang?")
        self.play(FadeIn(b0))
        self.pause(2.0)

        # 2
        self.schritt("Zuerst gibst du die Hälfte aus. Dann zahlst du 4 Fr. für eine Glace. Jetzt hast du 6 Fr.")
        self.play(GrowArrow(p1[0]), FadeIn(p1[1]), FadeIn(b1))
        self.play(GrowArrow(p2[0]), FadeIn(p2[1]), FadeIn(b2))
        self.pause(3.0)

        # 3
        r2 = box(r"6", XS[2], YR, ROT)
        q2 = pfeil(1, YR, r"+4", ROT, rueck=True)
        r1 = box(r"10", XS[1], YR, ROT)
        self.schritt("Schritt 1: Hinten anfangen. Zuletzt kam «minus 4». Umgekehrt: plus 4. 6 + 4 = 10.")
        self.play(TransformFromCopy(b2, r2))
        self.play(GrowArrow(q2[0]), FadeIn(q2[1]))
        self.play(FadeIn(r1))
        self.pause(2.5)

        # 4
        q1 = pfeil(0, YR, r"\cdot 2", ROT, rueck=True)
        r0 = box(r"20", XS[0], YR, ROT)
        self.schritt("Schritt 2: Davor kam «durch 2». Umgekehrt: mal 2. 10 · 2 = 20 Fr.")
        self.play(GrowArrow(q1[0]), FadeIn(q1[1]))
        self.play(FadeIn(r0))
        self.pause(2.5)

        # 5
        probe = formel(r"\text{Probe: } 20 : 2 = 10, \quad 10 - 4 = 6 \ \checkmark", 40, color=GOLD).move_to(V(0, -1.9))
        self.schritt("Probe vorwärts: 20 : 2 = 10 und 10 − 4 = 6. Es stimmt! Am Anfang waren es 20 Fr.")
        self.play(Write(probe))
        self.play(Transform(b0[1], formel(r"20", 42, color=GRUEN).move_to(V(XS[0], YV))), b0[0].animate.set_color(GRUEN))
        self.play(Transform(b1[1], formel(r"10", 42, color=GRUEN).move_to(V(XS[1], YV))), b1[0].animate.set_color(GRUEN))
        self.pause(2.5)

        # 6
        self.schritt("Merke: Hinten beginnen, jeden Schritt umkehren – und am Schluss vorwärts prüfen.")
        self.merksatz(VGroup(q1, q2, r0, r1, r2), ROT)
        self.pause(3.5)
