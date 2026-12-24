from matheo_stil import *

META = {
    "id": "groessen-komma-wandert",
    "titel": "Längen umrechnen – das Komma wandert",
    "lernziele": ["M1K3-3b-1"],
    "uebungen": ["3b-mass", "bw-mass-1"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "In der Stellentafel bleiben die Ziffern stehen. Beim Wechsel der Einheit rückt nur das Komma "
                "hinter die Spalte der neuen Einheit; leere Spalten werden mit 0 gefüllt.",
    "merksatz": "Kleinere Einheit → grössere Masszahl (×10 pro Spalte). Grössere Einheit → kleinere Masszahl (:10 pro Spalte).",
}

SP = ["km", "", "", "m", "dm", "cm", "mm"]
B = 1.45                                   # Spaltenbreite
X0 = -3.5 * B                              # linker Rand
YK, YZ = 2.1, 1.05                         # Kopfzeile, Ziffernzeile


def sx(i):
    return X0 + (i + 0.5) * B


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Längen umrechnen")

        # 1 — Stellentafel
        rahmen = VGroup(Rectangle(width=7 * B, height=0.8, stroke_width=3, color=TINTE).move_to(V(0, YK)),
                        Rectangle(width=7 * B, height=1.3, stroke_width=3, color=TINTE).move_to(V(0, YZ)),
                        *[Line(V(X0 + i * B, YK + 0.4), V(X0 + i * B, YZ - 0.65), stroke_width=2) for i in range(1, 7)])
        kopf = VGroup(*[Text(n, font_size=30, weight=BOLD).move_to(V(sx(i), YK)) for i, n in enumerate(SP) if n],
                      Text("100 m", font_size=18, color=GRAU).move_to(V(sx(1), YK)),
                      Text("10 m", font_size=18, color=GRAU).move_to(V(sx(2), YK)))
        mal = VGroup(*[formel(r"\cdot 10", 30, color=GRAU).move_to(V(X0 + i * B, YK + 0.65)) for i in range(1, 7)])
        self.schritt("Die Längeneinheiten in der Stellentafel: Von Spalte zu Spalte ist es 10-mal kleiner.")
        self.play(Create(rahmen), FadeIn(kopf), run_time=1.5)
        self.play(FadeIn(mal, lag_ratio=0.3), run_time=1.5)
        self.pause(2)

        # 2 — 2.35 m eintragen
        z = {3: formel("2", 72).move_to(V(sx(3), YZ)), 4: formel("3", 72).move_to(V(sx(4), YZ)), 5: formel("5", 72).move_to(V(sx(5), YZ))}
        komma = Dot(V(X0 + 4 * B, YZ - 0.4), radius=0.11, color=ROT)
        marke = Rectangle(width=B, height=0.8, stroke_width=0, fill_color=GELB, fill_opacity=0.55).move_to(V(sx(3), YK))
        gl = formel(r"2.35\ \text{m}", 60).move_to(V(0, -0.7))
        self.schritt("2.35 m bedeutet: 2 m, 3 dm und 5 cm. Das Komma steht hinter der m-Spalte.")
        self.add(marke, kopf); self.play(FadeIn(marke), Write(gl))
        self.play(*[FadeIn(m, shift=UP * 0.3) for m in z.values()], FadeIn(komma))
        self.pause(3)

        def wechsel(spalte, tex, extra=()):
            neu = formel(tex, 60).move_to(V(0, -0.7))
            self.play(komma.animate.move_to(V(X0 + (spalte + 1) * B, YZ - 0.4)), marke.animate.move_to(V(sx(spalte), YK)),
                      *extra, run_time=1.4)
            self.play(ReplacementTransform(self.gl, neu))
            self.gl = neu
        self.gl = gl

        # 3 — dm
        self.schritt("In dm: Das Komma rückt hinter die dm-Spalte. Die Ziffern bleiben stehen.")
        wechsel(4, r"2.35\ \text{m} = 23.5\ \text{dm}")
        self.pause(2.5)

        # 4 — cm
        self.schritt("In cm: noch eine Spalte weiter. Hinter dem Komma steht nichts mehr.")
        wechsel(5, r"2.35\ \text{m} = 235\ \text{cm}")
        self.pause(2.5)

        # 5 — mm
        n6 = formel("0", 72, color=BLAU).move_to(V(sx(6), YZ))
        self.schritt("In mm: Die leere Spalte wird mit einer 0 gefüllt.")
        wechsel(6, r"2.35\ \text{m} = 2350\ \text{mm}", [FadeIn(n6, shift=UP * 0.3)])
        self.pause(2.5)

        # 6 — km
        nullen = [formel("0", 72, color=BLAU).move_to(V(sx(i), YZ)) for i in (0, 1, 2)]
        self.schritt("In km: Das Komma wandert nach links. Auch hier füllen Nullen die leeren Spalten.")
        wechsel(0, r"2.35\ \text{m} = 0.00235\ \text{km}", [FadeOut(n6), *[FadeIn(n, shift=UP * 0.3) for n in nullen]])
        self.pause(3)

        # 7 — Merksatz
        merk = formel(r"1\ \text{m} = 10\ \text{dm} = 100\ \text{cm} = 1000\ \text{mm}", 46).move_to(V(0, -2.0))
        self.schritt("Die Ziffern bleiben – nur das Komma und die Einheit wechseln.")
        self.play(Write(merk))
        self.merksatz(merk)
        self.pause(3.5)
