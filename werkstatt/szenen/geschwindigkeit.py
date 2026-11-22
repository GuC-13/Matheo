from matheo_stil import *

META = {
    "id": "geschwindigkeit-weg-zeit",
    "titel": "Geschwindigkeit – wie viele km in einer Stunde?",
    "lernziele": ["M2K9-9a-1", "M2K9-9a-3"],
    "uebungen": ["m2-9a-v", "m2-9a-s", "m2-9a-zeit"],
    "kernidee": "Die Geschwindigkeit sagt, wie weit man in 1 Stunde kommt: Weg durch Zeit. "
                "Daraus folgen auch Weg = Geschwindigkeit · Zeit und Zeit = Weg : Geschwindigkeit.",
    "merksatz": "v = s : t   ·   s = v · t   ·   t = s : v",
}

X0, K = -6.0, 0.2        # Strasse: 1 km = 0.2 Einheiten
Y = 1.0
x = lambda km: X0 + K * km


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Wie schnell ist das Velo?")
        strasse = Line(V(x(0), Y), V(x(45), Y), color=GRAU, stroke_width=10)
        km = VGroup(*[VGroup(Line(V(x(k), Y - 0.2), V(x(k), Y + 0.2), stroke_width=3),
                             formel(str(k) + r"\ \text{km}", 26).move_to(V(x(k), Y - 0.45))) for k in (0, 15, 30, 45)])
        velo = Dot(V(x(0), Y + 0.35), radius=0.16, color=BLAU)

        # 1
        self.schritt("Ein Velo fährt 30 km in 2 Stunden. Wie schnell ist es?")
        self.play(Create(strasse), FadeIn(km[:3]), FadeIn(velo))
        uhr = [formel(r"%d\ \text{h}" % i, 30, color=BLAU).move_to(V(x(15 * i), Y + 0.8)) for i in (1, 2, 3)]
        self.play(velo.animate.move_to(V(x(30), Y + 0.35)), run_time=2.5, rate_func=linear)
        self.play(FadeIn(uhr[1]))
        self.pause(2.0)

        # 2 – pro Stunde
        self.schritt("Geschwindigkeit heisst: Wie viele km schafft es in 1 Stunde?")
        self.play(velo.animate.move_to(V(x(0), Y + 0.35)), run_time=0.6)
        self.play(velo.animate.move_to(V(x(15), Y + 0.35)), run_time=1.25, rate_func=linear)
        self.play(FadeIn(uhr[0]))
        self.pause(2.0)

        # 3 – v = s : t
        f1 = formel(r"v = s : t", 42, color=ROT).move_to(V(-4.0, -0.6))
        b1 = formel(r"30 : 2 = 15\ \tfrac{\text{km}}{\text{h}}", 38).move_to(V(-4.0, -1.6))
        self.schritt("30 km auf 2 Stunden verteilt: 30 : 2 = 15. Das Velo fährt 15 km pro Stunde.")
        self.play(Write(f1))
        self.play(Write(b1))
        self.pause(2.5)

        # 4 – s = v · t
        f2 = formel(r"s = v \cdot t", 42, color=GRUEN).move_to(V(0.0, -0.6))
        b2 = formel(r"15 \cdot 3 = 45\ \text{km}", 38).move_to(V(0.0, -1.6))
        self.schritt("Wie weit kommt es in 3 Stunden? Jede Stunde 15 km: 15 · 3 = 45 km.")
        self.play(FadeIn(km[3]), velo.animate.move_to(V(x(30), Y + 0.35)))
        self.play(velo.animate.move_to(V(x(45), Y + 0.35)), FadeIn(uhr[2]), run_time=1.2, rate_func=linear)
        self.play(Write(f2))
        self.play(Write(b2))
        self.pause(2.5)

        # 5 – t = s : v
        f3 = formel(r"t = s : v", 42, color=VIOLETT).move_to(V(4.0, -0.6))
        b3 = formel(r"60 : 15 = 4\ \text{h}", 38).move_to(V(4.0, -1.6))
        self.schritt("Wie lange braucht es für 60 km? Wie oft passen 15 km in 60 km? 60 : 15 = 4 h.")
        self.play(Write(f3))
        self.play(Write(b3))
        self.pause(2.5)

        # 6
        self.schritt("Merke: v = Weg durch Zeit. Daraus kannst du auch Weg oder Zeit ausrechnen.")
        self.merksatz(VGroup(f1, f2, f3))
        self.pause(3.5)
