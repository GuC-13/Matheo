from matheo_stil import *

META = {
    "id": "budget-prozent",
    "titel": "Ein Budget in Prozent aufteilen",
    "lernziele": ["M2K5-5b-3", "M3K6-6a-3"],
    "uebungen": ["m2-5b-budget", "3b-wert"],
    "kernidee": "Ist ein Budget in Prozent aufgeteilt, rechnet man zuerst 1 % aus (Ganzes durch 100) und nimmt dann "
                "mal die Prozentzahl. Zur Kontrolle müssen alle Beträge zusammen wieder das Ganze ergeben.",
    "merksatz": "Betrag = Ganzes : 100 · Prozentzahl. Kontrolle: Summe = Ganzes.",
}

TEILE = [("Unterkunft", 45, BLAU), ("Essen", 30, GRUEN), ("Reise", 15, ROT), ("Programm", 10, VIOLETT)]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Ein Budget in Prozent")
        X = 3.0
        M = V(-4.0, 0.2)

        # 1
        self.schritt("Für ein Klassenlager stehen 2400 Fr. zur Verfügung. So wird es aufgeteilt:")
        winkel = PI / 2
        sek = VGroup()
        for name, p, f in TEILE:
            w = -p / 100 * TAU
            s = Sector(radius=1.8, start_angle=winkel, angle=w, arc_center=M, color=f, fill_opacity=0.6, stroke_color=WHITE, stroke_width=2)
            mitte = winkel + w / 2
            lab = Text(f"{p} %", font_size=22).move_to(M + 1.15 * V(np.cos(mitte), np.sin(mitte)))
            sek.add(VGroup(s, lab))
            winkel += w
        self.play(LaggedStart(*[FadeIn(s) for s in sek], lag_ratio=0.3))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Zuerst 1 % ausrechnen: 2400 Fr. durch 100 = 24 Fr.")
        e = formel(r"1\,\% = 2400 : 100 = 24 \text{ Fr.}", 42).move_to(V(X, 2.1))
        self.play(Write(e))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Dann mal die Prozentzahl: Unterkunft 45 · 24 = 1080 Fr. Genauso für die anderen.")
        zeilen = VGroup(*[Text(f"{n}: {p} · 24 = {p * 24} Fr.", font_size=26, color=f) for n, p, f in TEILE]
                        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(V(X, 0.5))
        for z in zeilen:
            self.play(FadeIn(z), run_time=0.7)
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Kontrolle: 1080 + 720 + 360 + 240 = 2400 Fr. Stimmt!")
        k = formel(r"1080 + 720 + 360 + 240 = 2400\;\checkmark", 38, color=GRUEN).move_to(V(X, -1.0))
        self.play(Write(k))
        self.pause(2.0)

        # 5
        m = Text("Betrag = Ganzes : 100 · Prozentzahl", font_size=28).move_to(V(0.5, -2.3))
        self.schritt("Merke: Zuerst 1 % ausrechnen, dann mal die Prozentzahl. Am Schluss die Summe kontrollieren.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
