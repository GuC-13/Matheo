from matheo_stil import *

META = {
    "id": "daten-strichliste-saeulendiagramm",
    "titel": "Von der Strichliste zum Säulendiagramm",
    "lernziele": ["M1K3-3a-1"],
    "uebungen": ["3a-strich", "3a-chart", "3a-chart-tap"],          # Mathe-Duell-Übungen (IDs)
    "kernidee": "Daten werden zuerst gezählt (Strichliste), dann als Zahl in die Tabelle geschrieben. "
                "Im Säulendiagramm wird jede Zahl zu einer Säule mit genau dieser Höhe.",
    "merksatz": "Säulendiagramm: Achsen beschriften, gleichmässige Skala, gleich breite Säulen mit Abstand.",
}

DATEN = [("zu Fuss", 7, BLAU), ("Velo", 9, GRUEN), ("Bus", 5, GELB), ("Auto", 3, ROT)]
ZY = [1.5, 0.6, -0.3, -1.2]                    # Zeilenhöhen der Tabelle
OX, OY, EH = 1.3, -2.0, 0.42                   # Diagramm: Ursprung, Höhe einer Einheit
SX = [2.2, 3.4, 4.6, 5.8]                      # Säulenmitten


def striche(n, x, y):
    g = VGroup()
    for i in range(n):
        b, k = divmod(i, 5)
        x0 = x + b * 1.0
        if k < 4:
            g.add(Line(V(x0 + k * 0.17, y - 0.22), V(x0 + k * 0.17, y + 0.22), stroke_width=4))
        else:
            g.add(Line(V(x0 - 0.1, y - 0.18), V(x0 + 0.61, y + 0.18), stroke_width=4))
    return g


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Von der Strichliste zum Säulendiagramm")

        # 1 — Strichliste
        namen = VGroup(*[Text(n, font_size=28).move_to(V(-6.0, y), aligned_edge=LEFT) for (n, _, _), y in zip(DATEN, ZY)])
        listen = [striche(z, -4.1, y) for (_, z, _), y in zip(DATEN, ZY)]
        linien = VGroup(*[Line(V(-6.3, y - 0.45), V(-1.0, y - 0.45), color=GRAU, stroke_width=1.5) for y in [2.4] + ZY])
        self.schritt("Umfrage in einer Klasse: Wie kommst du zur Schule? Jede Antwort gibt einen Strich.")
        self.play(FadeIn(namen), FadeIn(linien))
        self.play(*[Create(l, lag_ratio=1) for l in listen], run_time=3.5)
        self.pause(2)

        # 2 — auszählen
        zahlen = [formel(str(z), 44).move_to(V(-1.6, y)) for (_, z, _), y in zip(DATEN, ZY)]
        self.schritt("Auszählen: Fünferbündel helfen. Die Anzahl kommt als Zahl in die Tabelle.")
        for l, z in zip(listen, zahlen):
            self.play(Indicate(l, color=ROT, scale_factor=1.1), FadeIn(z), run_time=0.9)
        self.pause(2)

        # 3 — Achsen
        xa = Line(V(OX, OY), V(6.7, OY), stroke_width=4)
        ya = Arrow(V(OX, OY), V(OX, OY + 10.9 * EH), buff=0, stroke_width=4, color=TINTE, max_tip_length_to_length_ratio=0.04)
        raster = VGroup(*[Line(V(OX, OY + i * EH), V(6.7, OY + i * EH), color=GRAU, stroke_width=1, stroke_opacity=0.6) for i in range(2, 11, 2)])
        skala = VGroup(*[formel(str(i), 28).move_to(V(OX - 0.35, OY + i * EH)) for i in range(0, 11, 2)])
        ytitel = Text("Anzahl", font_size=24).move_to(V(OX - 0.2, OY + 11.4 * EH))
        xnamen = VGroup(*[Text(n, font_size=22).move_to(V(x, OY - 0.35)) for (n, _, _), x in zip(DATEN, SX)])
        self.schritt("Das Diagramm braucht zwei Achsen: unten die Antworten, links die Anzahl.")
        self.play(Create(xa), Create(ya))
        self.play(FadeIn(skala), FadeIn(raster), FadeIn(ytitel), FadeIn(xnamen))
        self.pause(2.5)

        # 4 — Säulen
        saeulen, oben = [], []
        self.schritt("Jede Zahl wird zu einer Säule – genau so hoch wie die Anzahl.")
        for (_, z, farbe), x, zahl in zip(DATEN, SX, zahlen):
            s = Rectangle(width=0.8, height=z * EH, color=TINTE, stroke_width=3, fill_color=farbe, fill_opacity=0.7)
            s.move_to(V(x, OY + z * EH / 2))
            t = formel(str(z), 34).move_to(V(x, OY + z * EH + 0.3))
            self.play(GrowFromEdge(s, DOWN), TransformFromCopy(zahl, t), run_time=1.1)
            saeulen.append(s); oben.append(t)
        self.pause(2)

        # 5 — Regeln
        self.schritt("Wichtig: gleichmässige Skala, gleich breite Säulen mit Abstand, beschriftete Achsen.")
        self.play(Indicate(skala, color=ROT, scale_factor=1.15))
        self.play(*[Indicate(s, color=TINTE, scale_factor=1.06) for s in saeulen])
        self.play(Indicate(xnamen, color=ROT, scale_factor=1.1), Indicate(ytitel, color=ROT, scale_factor=1.1))
        self.pause(1.5)

        # 6 — lesen
        self.schritt("Auf einen Blick: Am meisten kommen mit dem Velo, am wenigsten mit dem Auto.")
        self.play(Indicate(saeulen[1], color=GRUEN, scale_factor=1.1), Indicate(oben[1], scale_factor=1.5))
        self.play(Indicate(saeulen[3], color=ROT, scale_factor=1.1), Indicate(oben[3], scale_factor=1.5))
        self.pause(3)
