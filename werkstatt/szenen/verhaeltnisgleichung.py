from matheo_stil import *

META = {
    "id": "verhaeltnisgleichung",
    "titel": "Verhältnisgleichung – proportionale Sachaufgaben",
    "lernziele": ["M2K3-3b-3", "M3K6-6a-9"],
    "uebungen": ["m2-3b-1", "m2-3b-sach"],
    "kernidee": "Bei proportionalen Grössen bleibt das Verhältnis gleich. Man schreibt zwei gleiche Brüche auf "
                "und löst nach x auf: 3/12 = 5/x. Über Kreuz malnehmen hilft.",
    "merksatz": "Proportional: Verhältnis bleibt gleich → zwei gleiche Brüche.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Die Verhältnisgleichung")
        X = 3.4

        # 1
        self.schritt("3 kg Äpfel kosten 12 Franken. Was kosten 5 kg?")
        t = VGroup(Text("3 kg  →  12 Fr.", font_size=34), Text("5 kg  →  x Fr.", font_size=34, color=BLAU)
                   ).arrange(DOWN, buff=0.4).move_to(V(-3.6, 1.6))
        self.play(FadeIn(t))
        self.pause(2.0)

        # 2
        self.schritt("Schritt 1: Doppelt so viele Kilo kosten doppelt so viel. Das Verhältnis bleibt gleich.")
        g = MathTex(r"\frac{3}{12} = \frac{5}{x}", font_size=64, color=BLAU).move_to(V(X - 0.4, 1.6))
        self.play(Write(g))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Über Kreuz malnehmen: 3 mal x ist gleich 12 mal 5.")
        k1 = Line(g[0][0].get_center(), g[0][7].get_center(), buff=0.25, color=ROT, stroke_width=3)
        k2 = Line(g[0][2:4].get_center(), g[0][5].get_center(), buff=0.3, color=ROT, stroke_width=3)
        self.play(Create(k1), Create(k2))
        z = formel(r"3 \cdot x = 12 \cdot 5 = 60", 46).move_to(V(X - 0.2, 0.2))
        self.play(Write(z))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Durch 3 teilen. 5 kg kosten 20 Franken.")
        e = formel(r"x = 60 : 3 = 20", 50, color=GRUEN).move_to(V(X - 0.2, -0.7))
        self.play(Write(e))
        self.pause(2.0)

        # 5
        self.schritt("Kontrolle: Ein Kilo kostet 4 Franken. 5 mal 4 ist 20. Stimmt!")
        k = formel(r"12 : 3 = 4 \;\Rightarrow\; 5 \cdot 4 = 20\;\checkmark", 40, color=VIOLETT).move_to(V(-3.4, -0.2))
        self.play(Write(k))
        self.pause(2.0)

        # 6
        m = Text("Proportional: Verhältnis bleibt gleich\n→ zwei gleiche Brüche", font_size=28).move_to(V(0, -2.2))
        self.schritt("Merke: Bei proportionalen Grössen bleibt das Verhältnis gleich. Zwei gleiche Brüche aufschreiben.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
