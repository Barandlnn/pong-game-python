import time
from paddle import Paddle
from turtle import Screen
from ball import Ball
from scoreboard import Scoreboard

PADDLE_COLLISION_DISTANCE = 50
RIGHT_PADDLE_X_LIMIT = 320
LEFT_PADDLE_X_LIMIT = -320

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()

screen.onkeypress(r_paddle.go_up,"Up")
screen.onkeypress(r_paddle.go_down,"Down")

screen.onkeypress(l_paddle.go_up,"w")
screen.onkeypress(l_paddle.go_down,"s")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(r_paddle) < PADDLE_COLLISION_DISTANCE and ball.xcor() > RIGHT_PADDLE_X_LIMIT:
        ball.bounce_x()

    if ball.distance(l_paddle) < PADDLE_COLLISION_DISTANCE and ball.xcor() < LEFT_PADDLE_X_LIMIT:
        ball.bounce_x()

    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()


screen.exitonclick()