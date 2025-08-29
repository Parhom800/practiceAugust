import math
import turtle 

class Heptagon:
    def __init__(self):
        self.side = float(input("Введите длину стороны гептагона: "))
        self.n = 7  # число сторон

    def opis_okr(self):  # Радиус и площадь описанной окружности
        self.R = self.side / (2 * math.sin(math.pi / self.n))
        self.S_opis = math.pi * self.R ** 2
        print(f"Радиус и площадь окружности, описанной около гептагона со стороной {self.side}:")
        print(" Радиус =", self.R, "\n Площадь =", self.S_opis)

    def vpis_okr(self):  # Радиус и площадь вписанной окружности
        self.r = self.side / (2 * math.tan(math.pi / self.n))
        self.S_vpis = math.pi * self.r ** 2
        print(f"Радиус и площадь окружности, вписанной в гептагон со стороной {self.side}:")
        print(" Радиус =", self.r, "\n Площадь =", self.S_vpis)

    def S_P_hept(self):  # Площадь и периметр гептагона
        self.P = self.n * self.side
        self.S = (self.n * self.side ** 2) / (4 * math.tan(math.pi / self.n))
        print(f"Периметр и площадь гептагона со стороной {self.side}:")
        print(" Периметр =", self.P, "\n Площадь =", self.S)

    def risunok(self):  # рисование
        pen = turtle.Turtle()
        pen.color("red")
        pen.circle(self.R, steps=self.n)  # гептагон
        pen.color("blue")
        pen.circle(self.R)  # описанная окружность
        pen.color("yellow")
        pen.circle(self.r)  # вписанная окружность

    def __del__(self):
        print("Класс удален")


def main():
    hept = Heptagon()
    hept.opis_okr()
    hept.vpis_okr()
    hept.S_P_hept()
    hept.risunok()
    

