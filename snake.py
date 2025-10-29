import turtle
import time
import random

delay = 0.1

#score
score = 0
high_score = 0
 

#set up screen
wn = turtle.Screen()
wn.title("Snake game")
wn.bgcolor('lightblue')
wn.setup(width=600, height=600)
wn.tracer(0) #turn off the screen

#snake head
head = turtle.Turtle()
head.speed(0)
head.shape("circle")
head.color("teal")
head.penup()
head.goto(0,0)
head.direction = "stop"

# Eyes for head
eye1 = turtle.Turtle()
eye1.shape("circle")
eye1.color("white")
eye1.shapesize(0.3, 0.3)
eye1.penup()

eye2 = turtle.Turtle()
eye2.shape("circle")
eye2.color("white")
eye2.shapesize(0.3, 0.3)
eye2.penup()

#food 
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("crimson")
food.penup()
food.goto(0,100)

segments =[]

#pen
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("Score: 0 High Score: 0", align="center", font=("Courier", 24, "normal"))

#game over text

game_over_text = turtle.Turtle()
game_over_text.speed(0)
game_over_text.color("black")
game_over_text.penup()
game_over_text.hideturtle()

#function
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

def update_eyes():
    if head.direction == "up":
        eye1.goto(head.xcor() - 6, head.ycor() + 10)
        eye2.goto(head.xcor() + 6, head.ycor() + 10)
    elif head.direction == "down":
        eye1.goto(head.xcor() - 6, head.ycor() - 10)
        eye2.goto(head.xcor() + 6, head.ycor() - 10)
    elif head.direction == "left":
        eye1.goto(head.xcor() - 10, head.ycor() + 6)
        eye2.goto(head.xcor() - 10, head.ycor() - 6)
    elif head.direction == "right":
        eye1.goto(head.xcor() + 10, head.ycor() + 6)
        eye2.goto(head.xcor() + 10, head.ycor() - 6)
    else:
        eye1.goto(head.xcor() - 6, head.ycor() + 6)
        eye2.goto(head.xcor() + 6, head.ycor() + 6)

def reset_game():
    global score, delay
    time.sleep(1)
    head.goto(0, 0)
    head.direction = "stop"

    # Hide segments
    for segment in segments:
        segment.goto(1000, 1000)
    segments.clear()

    # Reset score and delay
    score = 0
    delay = 0.1

    # Clear Game Over text
    game_over_text.clear()

    # Update score display
    pen.clear()
    pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

#keyboard binding
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

#main game loop

while True:
    wn.update()
    update_eyes()

    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        game_over_text.goto(0, 0)
        game_over_text.write("💀 GAME OVER 💀", align="center", font=("Courier", 36, "bold"))
        reset_game()

    #check for a collision with the border
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        game_over_text.write("💀 GAME OVER 💀", align="center", font=("Courier", 36, "bold"))

        head.direction = "stop"

        #hide the segments
        for segment in segments:
            segment.goto(1000, 1000)

        #clear the segments list
        segments.clear()

        #reset the score
        score = 0

        #reset the delay
        delay = 0.15

        #update score display
        pen.clear()
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))


    if head.distance(food) < 20:
        #move the food to a random spot
        x = random.randint(-290,290)
        y = random.randint(-290,290)
        food.goto(x,y)

        # Add segment (gradasi warna)
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("circle")
        colors = ["#66BB6A", "#43A047", "#2E7D32"]
        new_segment.color(random.choice(colors))
        new_segment.penup()
        segments.append(new_segment)
        
        #add a segment
        # new_segment = turtle.Turtle()
        # new_segment.speed(0)
        # new_segment.shape("circle")
        # new_segment.color("seagreen")
        # new_segment.penup()
        # segments.append(new_segment)

        #shorten the delay
        delay -= 0.001

        #increase the score
        score += 1

        if score > high_score:
             high_score = score

        pen.clear()
        pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    #move the end segments first in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)
    
    #move segment 0 to where the head is
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)


    move()

    #check for head collision with the body segments
    # for segment in segments:
    #     if segment.distance(head) < 20:
    #         time.sleep(1)
    #         head.goto(0,0)
    #         head.direction = "stop"

    for segment in segments:
        if segment.distance(head) < 20:
            game_over_text.goto(0, 0)
            game_over_text.write("💀 GAME OVER 💀", align="center", font=("Courier", 36, "bold"))
            reset_game()


        #hide the segments
            for segment in segments:
                segment.goto(1000, 1000)

            #clear the segments list
            segments.clear()

            #Reset the score
            score = 0

            #reset the delay
            delay = 0.1

            #update score display
            pen.clear()
            pen.write("Score: {} High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))
    
    time.sleep(delay)


wn.mainloop()