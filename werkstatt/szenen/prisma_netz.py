from matheo_stil import *

META = {
    "id": "prisma-netz",
    "titel": "Das Netz eines Prismas – vollständig?",
    "lernziele": ["M2K4-4a-2"],
    "uebungen": ["m2-4a-1", "4a-faces"],
    "kernidee": "Ein Prismennetz hat zwei gleiche Grundflächen und so viele Rechtecke, wie die Grundfläche Seiten "
                "hat. Jedes Rechteck ist so breit wie eine Seite der Grundfläche und so hoch wie das Prisma.",
    "merksatz": "Prismennetz: 2 Grundflächen + 1 Rechteck pro Seite der Grundfläche.",
}

S = 0.55
H = 2.6


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Das Netz eines Prismas")
        X = 3.6
        x0, y0 = -6.0, -1.3
        breiten = [3, 4, 5]
        farben = [GRUEN, GELB, VIOLETT]
        recs = VGroup()
        x = x0
        for b, f in zip(breiten, farben):
            recs.add(Rectangle(width=b * S, height=H, color=TINTE, stroke_width=3, fill_color=f, fill_opacity=0.45)
                     .move_to(V(x + b * S / 2, y0 + H / 2)))
            x += b * S
        oben = Polygon(V(x0, y0 + H), V(x0 + 3 * S, y0 + H), V(x0, y0 + H + 4 * S * 0.6), color=TINTE, stroke_width=3,
                       fill_color=BLAU, fill_opacity=0.55)
        unten = Polygon(V(x0, y0), V(x0 + 3 * S, y0), V(x0, y0 - 4 * S * 0.6), color=TINTE, stroke_width=3,
                        fill_color=BLAU, fill_opacity=0.55)
        d = Polygon(V(X - 1.0, 1.4), V(X + 0.65, 1.4), V(X - 1.0, 2.5), color=TINTE, stroke_width=3, fill_color=BLAU, fill_opacity=0.55)
        dl = VGroup(Text("3", font_size=24).move_to(V(X - 0.2, 1.15)), Text("4", font_size=24).move_to(V(X - 1.25, 1.95)),
                    Text("5", font_size=24).move_to(V(X + 0.0, 2.15)))

        # 1
        self.schritt("Die Grundfläche des Prismas ist ein Dreieck mit den Seiten 3, 4 und 5 cm.")
        self.play(FadeIn(d), FadeIn(dl))
        self.pause(1.5)

        # 2
        self.schritt("Schritt 1: Für jede Seite gibt es ein Rechteck. Es ist so breit wie die Seite und so hoch wie das Prisma.")
        self.play(LaggedStart(*[FadeIn(r) for r in recs], lag_ratio=0.4))
        bl = VGroup(*[Text(str(b), font_size=24).move_to(r.get_bottom() + UP * 0.3) for b, r in zip(breiten, recs)])
        self.play(FadeIn(bl))
        self.pause(2.0)

        # 3
        self.schritt("Schritt 2: Oben und unten kommt je eine Grundfläche dazu – an eine passende Kante.")
        self.play(FadeIn(oben), FadeIn(unten))
        self.pause(2.0)

        # 4
        self.schritt("Schritt 3: Kontrolle: 2 Dreiecke + 3 Rechtecke = 5 Flächen. Das Netz ist vollständig.")
        k = formel(r"2 + 3 = 5 \text{ Flächen}", 42, color=GRUEN).move_to(V(X, 0.2))
        self.play(Write(k))
        self.pause(2.0)

        # 5
        m = Text("2 Grundflächen\n+ 1 Rechteck pro Seite", font_size=28).move_to(V(X, -1.3))
        self.schritt("Merke: Ein Prismennetz hat 2 Grundflächen und ein Rechteck für jede Seite der Grundfläche.")
        self.play(FadeIn(m))
        self.merksatz(m, GRUEN)
        self.pause(3.5)
