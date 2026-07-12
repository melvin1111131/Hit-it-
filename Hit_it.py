from turtle import *
from random import randint

class Sprite(Turtle):
    def __init__(self, x, y, shape, color):
        super().__init__()
        self.speed(0)
        self.shape(shape)
        self.penup()
        self.color(color)
        self.goto(x,y)

    def Up(self):
        self.goto(self.xcor(), self.ycor() + 7)
    def Down(self):
        self.goto(self.xcor(), self.ycor() - 7)
    def Right(self):
        self.goto(self.xcor() + 7, self.ycor())
    def Left(self):
        self.goto(self.xcor() - 7, self.ycor())

    def dance(self, x, y):
        self.goto(x,y)
        self.left(60)
        self.pendown()
        self.forward(70)
        self.right(135)
        self.forward(70)
        self.left(45)
        self.penup()
        self.forward(20)
        self.pendown()
        self.circle(30)
        self.penup()
        self.forward(70)
        self.pendown()
        self.left(90)
        self.forward(70)
        self.left(180)
        self.forward(35)
        self.left(90)
        self.forward(35)
        self.left(180)
        self.forward(70)
        self.hideturtle()
    def collide(self, target):
        dist = self.distance(target.xcor(), target.ycor())
        return dist < 30

    def move(self,x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.goto(x1, y1)
        self.seth(self.towards(x2, y2))
    def step(self):
        self.forward(25)
        if self.distance(self.x2, self.y2) < 25:
            self.move(self.x2, self.y2, self.x1, self.y1)
            
scr = Screen()
scr.listen()

player = Sprite(0,-150, 'circle', 'orange')
enemy1 = Sprite(-150, 50, 'triangle', 'red')
enemy2 = Sprite(150, -50, 'triangle', 'red')
goal = Sprite(0, 150, 'square', 'green')

enemy1.move(-150, 50, 150, 50)
enemy2.move(150, -50,-150, -50)

scr.onkey(player.Up, 'w')
scr.onkey(player.Down, 's')
scr.onkey(player.Right, 'd')
scr.onkey(player.Left, 'a')

scr.onkey(player.Up, 'Up')
scr.onkey(player.Down, 'Down')
scr.onkey(player.Right, 'Right')
scr.onkey(player.Left, 'Left')

count = 0
while count < 3:
    enemy1.step()
    enemy2.step()
    if player.collide(goal):
        count += 1
        player.goto(0,-150)
    if player.collide(enemy1) or player.collide(enemy2):
        player.goto(0,-150)
        enemy1.dance(-70,0)
        enemy2.seth(0)
        enemy2.dance(-90,-60)
        break

if count >= 3:
    player.goto(-235,0)
    player.write('Победитель! Чемпион! Молодец сынок!', font = ('Times New Roman', 20, 'bold'))

player.hideturtle()
enemy1.hideturtle() 
enemy2.hideturtle()  
goal.hideturtle() 
