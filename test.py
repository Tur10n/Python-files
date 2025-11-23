import turtle as t

# Set up the turtle screen
t.speed(1)  # Set the drawing speed (1 is slowest)
t.bgcolor("white")  # Set the background color

# Draw the car body
t.penup()
t.goto(-70, -30)
t.pendown()
t.color("blue")
t.begin_fill()
t.forward(150)  # Draw the main body of the car
t.left(90)
t.forward(30)
t.left(90)
t.forward(150)
t.left(90)
t.forward(30)
t.end_fill()

# Draw the car windows
t.penup()
t.goto(0, 0)
t.pendown()
t.color("black")
t.begin_fill()
t.goto(40, 0)
t.goto(25, 30)
t.goto(-45, 30)
t.goto(-60, 0)
t.end_fill()

# Draw the car wheels
t.penup()
t.goto(-25, -30)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(25)  # Draw the left wheel
t.end_fill()

t.penup()
t.goto(95, -30)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(25)  # Draw the right wheel
t.end_fill()

# Hide the turtle
t.hideturtle()

# Close the turtle graphics window when clicked
t.exitonclick()
