from matheo_stil import *

META = {
    "id": "marchzins-tage",
    "titel": "Marchzins – Zins für einen Teil des Jahres",
    "lernziele": ["M3K4-4a-4", "M3K4-4a-5"],
    "uebungen": ["m3-4a-mz"],
    "kernidee": "Liegt das Geld weniger als ein Jahr auf der Bank, gibt es nur einen Teil des Jahreszinses. "
                "Die Bank rechnet mit 360 Tagen pro Jahr und 30 Tagen pro Monat.",
    "merksatz": "Marchzins = Jahreszins : 360 · Anzahl Tage",
}

GOLD = "#C2850C"
B = 0.45
X0, YB = -6.2, 1.6
MON = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


class Clip(MatheoSzene):
    def construct(self):
        self.titel("Zins für ein paar Monate")
        X = 3.4
        kaest = VGroup(*[Rectangle(width=B, height=0.6, color=TINTE, stroke_width=2, fill_color=GRAU, fill_opacity=0.15)
                         .move_to(V(X0 + B / 2 + i * B, YB)) for i in range(12)])
        bs = VGroup(*[Text(m, font_size=20).move_to(V(X0 + B / 2 + i * B, YB + 0.55)) for i, m in enumerate(MON)])
        jahr = formel(r"1\ \text{Jahr} = 360\ \text{Tage}", 32).move_to(V(X0 + 2.7, YB - 0.65))

        # 1
        self.schritt("Du legst 3600 Fr. zu 2 % an – aber nur für 5 Monate. Wie viel Zins gibt es?")
        self.play(FadeIn(kaest), FadeIn(bs))
        self.pause(2.5)

        # 2
        jz = formel(r"\text{Jahreszins} = 3600 : 100 \cdot 2 = 72\ \text{Fr.}", 36).move_to(V(X, 2.1))
        self.schritt("Schritt 1: Zuerst der Zins für ein ganzes Jahr: 3600 : 100 · 2 = 72 Fr.")
        self.play(kaest.animate.set_fill(GRUEN, 0.35))
        self.play(Write(jz))
        self.pause(2.5)

        # 3
        self.schritt("Für die Bank hat jeder Monat 30 Tage, ein Jahr 360 Tage. 5 Monate = 150 Tage.")
        self.play(Write(jahr))
        self.play(kaest.animate.set_fill(GRAU, 0.15))
        self.play(LaggedStart(*[kaest[i].animate.set_fill(GOLD, 0.7) for i in range(5)], lag_ratio=0.15))
        t = formel(r"5 \cdot 30 = 150\ \text{Tage}", 36, color=GOLD).move_to(V(X0 + 2.7, YB - 1.45))
        self.play(Write(t))
        self.pause(2.5)

        # 4
        z1 = formel(r"1\ \text{Tag}: \ 72 : 360 = 0.20\ \text{Fr.}", 36).move_to(V(X, 0.9))
        self.schritt("Schritt 2: Zins für 1 Tag: 72 : 360 = 0.20 Fr.")
        self.play(Write(z1))
        self.pause(2.5)

        # 5
        z2 = formel(r"150\ \text{Tage}: \ 0.20 \cdot 150 = 30\ \text{Fr.}", 36, color=ROT).move_to(V(X, -0.2))
        self.schritt("Schritt 3: Für 150 Tage: 0.20 · 150 = 30 Fr. Das ist der Marchzins.")
        self.play(Write(z2))
        self.pause(2.5)

        # 6
        f = formel(r"\text{Marchzins} = \text{Jahreszins} : 360 \cdot \text{Tage}", 32).move_to(V(X, -1.5))
        self.schritt("Merke: Jahreszins durch 360 gibt den Zins für 1 Tag. Dann mal die Anzahl Tage.")
        self.play(Write(f))
        self.merksatz(f)
        self.pause(3.5)
