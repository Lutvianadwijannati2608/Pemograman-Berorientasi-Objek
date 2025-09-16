import turtle
import time

class SegitigaTurtle:
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.shape("turtle")
        self.t.color("blue")

    def gambar_segitiga(self, ukuran):
        for _ in range(3):
            self.t.forward(ukuran)
            self.t.left(120)

    def gerak(self, langkah, jumlah):
        for _ in range(jumlah):
            self.t.clear()
            self.gambar_segitiga(100)
            self.t.penup()
            self.t.forward(langkah)
            self.t.pendown()
            time.sleep(0.5)


# Membuat objek
segitiga = SegitigaTurtle()
segitiga.gerak(50, 5)
turtle.done()
