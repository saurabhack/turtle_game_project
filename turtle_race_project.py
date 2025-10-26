from turtle import Turtle,Screen
from tkinter import messagebox
import random
is_race_on=True
tim=Turtle()
screen=Screen()
screen.setup(width=500,height=400)

user_input=screen.textinput(title="make your bet",prompt="wich turtle will win the race? enter a color: ")
colors=["red","orange","yellow","green","blue","purple"]
y_position=[-70,-40,-10,20,50,80]
all_turtles=[] 

for turtle_index in range(0,6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-250,y=y_position[turtle_index])
    all_turtles.append(new_turtle)


while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor()>230:
            is_race_on=False
            winning_color=turtle.pencolor()
            if winning_color==user_input:
                messagebox.showinfo("showinfo",f"You've won! the {winning_color} turtle is the winner!")
            else:
                messagebox.showinfo("showinfo",f"You've lost! the {winning_color} turtle is the winner!")
        random_distance=random.randint(0,10)
        print("random_distance == ",random_distance)
        turtle.forward(random_distance)


screen.exitonclick()