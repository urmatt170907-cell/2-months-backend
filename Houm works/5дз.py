class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"


class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return self.live() + " | " + self.superpower()


class ViralCyborg(TikToker, Mutant):
    def ultimate_content(self):
        return self.live() + " | " + self.viral() + " | " + self.superpower()


class DonateMage(Streamer, TikToker):
    def ultimate_content(self):
        return self.live() + " | " + self.earn() + " | " + self.viral()


g1 = GlowStreamer()
g2 = ViralCyborg()
g3 = DonateMage()

print("GlowStreamer MRO:", GlowStreamer.mro())
print(g1.live())
print("Метод live() взят из Streamer, потому что он первый в наследовании")
print(g1.ultimate_content())

print()

print("ViralCyborg MRO:", ViralCyborg.mro())
print(g2.live())
print("Метод live() взят из TikToker, потому что он первый в наследовании")
print(g2.ultimate_content())

print()

print("DonateMage MRO:", DonateMage.mro())
print(g3.live())
print("Метод live() взят из Streamer, потому что он первый в наследовании")
print(g3.ultimate_content())