from matheo_stil import *

META = {
    "id": "massstab-karte",
    "titel": "Massstab 1 : 50 000 – von der Karte in die Wirklichkeit",
    "lernziele": ["M1K6-6b-2", "M3K2-2a-6", "M3K5-5d-5"],
    "uebungen": ["6b-massstab", "m3-2a-massstab"],
    "kernidee": "1 : 50 000 heisst: 1 cm auf der Karte sind 50 000 cm in Wirklichkeit, also 500 m. Karte → "
                "Wirklichkeit: mal 50 000. Wirklichkeit → Karte: durch 50 000. Beim Zeichnen im Massstab 1 : 10 "
                "wird alles 10-mal kleiner.",
    "merksatz": "Karte → Wirklichkeit: mal Massstabzahl. Wirklichkeit → Karte: durch Massstabzahl.",
}


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Massstab auf der Karte")
        X = 3.2
        karte = RoundedRectangle(width=6.0, height=3.4, corner_radius=0.15, color=TINTE, stroke_width=3,
                                 fill_color=GRUEN, fill_opacity=0.15).move_to(V(-3.6, 0.9))
        weg = VMobject(color=GRAU, stroke_width=4).set_points_smoothly(
            [V(-6.0, 0.2), V(-5.0, 0.9), V(-3.8, 0.5), V(-2.6, 1.4), V(-1.2, 1.2)])
        a, b = V(-5.6, 0.45), V(-1.6, 1.25)
        dorfA = VGroup(punkt(a, ROT, 0.11), Text("Au", font_size=24).next_to(a, DOWN, 0.12))
        dorfB = VGroup(punkt(b, ROT, 0.11), Text("Berg", font_size=24).next_to(b, DOWN, 0.2))
        ms = Text("1 : 50 000", font_size=26, weight=BOLD).move_to(V(-1.85, -0.4))

        # 1
        self.schritt("Auf der Karte steht der Massstab 1 : 50 000.")
        self.play(FadeIn(karte), Create(weg), FadeIn(dorfA), FadeIn(dorfB), FadeIn(ms))
        self.pause(2.0)

        # 2
        self.schritt("Das heisst: 1 cm auf der Karte sind 50 000 cm in Wirklichkeit. Das sind 500 m.")
        f0 = formel(r"1\text{ cm} \;\widehat{=}\; 50\,000\text{ cm} = 500\text{ m}", 38).move_to(V(X, 2.2))
        self.play(Write(f0))
        self.pause(2.5)

        # 3
        lin = Line(a, b, color=BLAU, stroke_width=5)
        self.schritt("Schritt 1: Auf der Karte messen. Von Au nach Berg sind es 6 cm (Luftlinie).")
        self.play(Create(lin))
        self.play(Write(Text("6 cm", font_size=26, color=BLAU).move_to((a + b) / 2 + V(0.95, -0.2))))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 2: Mal 50 000 rechnen. Dann in km umwandeln.")
        f1 = formel(r"6 \cdot 50\,000 = 300\,000\text{ cm}", 38).move_to(V(X, 1.2))
        f2 = formel(r"= 3\,000\text{ m} = 3\text{ km}", 38, color=GRUEN).move_to(V(X + 0.6, 0.55))
        self.play(Write(f1))
        self.play(Write(f2))
        self.pause(2.5)

        # 5
        self.schritt("Schritt 3: Umgekehrt geht es mit geteilt: 2 km in Wirklichkeit sind 4 cm auf der Karte.")
        f3 = formel(r"200\,000\text{ cm} : 50\,000 = 4\text{ cm}", 38, color=VIOLETT).move_to(V(X, -0.35))
        self.play(Write(f3))
        self.pause(2.5)

        # 6
        self.schritt("Beim Zeichnen im Massstab 1 : 10 wird alles 10-mal kleiner: 80 cm werden 8 cm.")
        tisch = Rectangle(width=0.8 * 1.2, height=0.5, color=TINTE, stroke_width=3, fill_color=GELB, fill_opacity=0.5).move_to(V(-5.2, -1.7))
        tt = Text("80 cm → 8 cm", font_size=26).next_to(tisch, RIGHT, 0.3)
        self.play(FadeIn(tisch), FadeIn(tt))
        self.pause(2.5)

        # 7
        m = Text("Karte → Wirklichkeit: mal 50 000\nWirklichkeit → Karte: durch 50 000", font_size=26).move_to(V(X, -1.6))
        self.schritt("Merke: Von der Karte in die Wirklichkeit mal, zurück durch die Massstabzahl.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
