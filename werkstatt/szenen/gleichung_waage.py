from matheo_stil import *

META = {
    "id": "gleichung-waage",
    "titel": "Gleichungen lösen – die Waage im Gleichgewicht",
    "lernziele": ["M1K8-8b-1"],
    "uebungen": ["8b-1"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Eine Gleichung ist eine Waage im Gleichgewicht. Wer auf beiden Seiten dasselbe wegnimmt oder beide "
                "Seiten gleich teilt, erhält das Gleichgewicht – bis x allein dasteht.",
    "merksatz": "Äquivalenzumformung: auf beiden Seiten dasselbe tun. Am Schluss die Probe machen.",
}

PY = -0.9                              # Höhe der Waagschalen


def kiste(x):
    r = Square(0.6, color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.7).move_to(V(x, PY + 0.33))
    return VGroup(r, formel("x", 30).move_to(r))


def kugel(x, reihe):
    return Dot(V(x, PY + 0.2 + reihe * 0.38), radius=0.17, color=ROT)


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Gleichungen lösen")
        X, XO = 3.2, 5.9

        # Waage
        balken = Line(V(-5.0, 1.7), V(-1.5, 1.7), stroke_width=6)
        staender = VGroup(Line(V(-3.25, 1.7), V(-3.25, -2.0), stroke_width=6), Line(V(-4.0, -2.0), V(-2.5, -2.0), stroke_width=6),
                          Triangle(color=TINTE, fill_color=TINTE, fill_opacity=1).scale(0.18).move_to(V(-3.25, 1.82)))
        schalen = VGroup()
        for mx in (-5.0, -1.5):
            schalen.add(Line(V(mx - 1.45, PY), V(mx + 1.45, PY), stroke_width=6),
                        Line(V(mx, 1.7), V(mx - 1.45, PY), stroke_width=2, color=GRAU), Line(V(mx, 1.7), V(mx + 1.45, PY), stroke_width=2, color=GRAU))
        Lk = [kiste(x) for x in (-6.0, -5.3, -4.6)]
        Lu = [kugel(-4.0, 0), kugel(-4.0, 1)]
        Rk = kiste(-2.55)
        Ru = [kugel(-1.95 + 0.4 * i, r) for r in (0, 1) for i in range(4)]

        # 1 — Gleichung = Waage
        g0 = formel("3x + 2 = x + 8", 48).move_to(V(X, 2.2))
        self.schritt("Eine Gleichung ist wie eine Waage im Gleichgewicht: 3x + 2 = x + 8.")
        self.play(Create(balken), Create(staender), Create(schalen), run_time=1.5)
        self.play(Write(g0))
        self.play(*[FadeIn(m) for m in Lk + Lu], run_time=0.8)
        self.play(FadeIn(Rk), *[FadeIn(m) for m in Ru], run_time=0.8)
        self.pause(2.5)

        def zeile(tex, y, op, weg, text):
            self.schritt(text)
            o = formel(op, 40, color=ROT).move_to(V(XO, y + 0.85))
            self.play(Write(o))
            self.play(*[FadeOut(m, shift=UP * 0.6) for m in weg], run_time=1.2)
            g = formel(tex, 48).move_to(V(X, y))
            self.play(Write(g))
            return g

        # 2 — x wegnehmen
        zeile("2x + 2 = 8", 1.35, r"|\ -x", [Lk[2], Rk],
              "Auf beiden Seiten eine Kiste x wegnehmen – die Waage bleibt im Gleichgewicht.")
        self.pause(2.5)

        # 3 — 2 wegnehmen
        zeile("2x = 6", 0.5, r"|\ -2", Lu + [Ru[3], Ru[7]],
              "Auf beiden Seiten 2 Kugeln wegnehmen. Jetzt stehen links nur noch Kisten.")
        self.pause(2.5)

        # 4 — halbieren
        g3 = zeile("x = 3", -0.35, r"|\ :2", [Lk[1], Ru[4], Ru[5], Ru[6]],
                   "2 Kisten wiegen 6 Kugeln. Beide Seiten halbieren: Eine Kiste wiegt 3 Kugeln.")
        self.merksatz(g3)
        self.pause(2.5)

        # 5 — Probe
        p1 = formel(r"3 \cdot 3 + 2 = 11", 38, color=GRUEN).move_to(V(X - 2.0, -1.6))
        p2 = formel(r"3 + 8 = 11", 38, color=GRUEN).move_to(V(X + 1.1, -1.6))
        haken = formel(r"\checkmark", 50, color=GRUEN).move_to(V(X + 2.9, -1.6))
        self.schritt("Probe: x = 3 in die erste Gleichung einsetzen. Links 11, rechts 11 – es stimmt.")
        self.play(Write(p1))
        self.play(Write(p2))
        self.play(FadeIn(haken))
        self.pause(3)

        # 6 — Merksatz
        self.schritt("So löst man jede Gleichung: auf beiden Seiten dasselbe tun, bis x allein steht.")
        self.pause(3.5)
