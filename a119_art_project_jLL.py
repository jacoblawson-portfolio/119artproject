import turtle as trtl
import random




#setup screen
screen_w = 1600
screen_h = 800
wn = trtl.Screen()
wn.tracer(0)
wn.colormode(255)
wn.bgcolor ("black")
wn.setup(width=screen_w, height=screen_h)


#setup turtle
painter = trtl.Turtle()
painter.speed(0)


#spears config
detection_turtles = []
turtle_distance = 20
new_turtle_x = 0
new_turtle_y = 0
new_turtle_head = 180
#draw spear
painter.color("orange")
painter.begin_poly()
painter.circle(5)
painter.penup()
painter.goto(0,10)
painter.down()
painter.circle(7)
painter.penup()
painter.goto(0,24)
painter.down()
painter.circle(12)
painter.up()
painter.goto(0,48)
painter.begin_fill()
painter.pendown()
painter.setheading(45)
painter.forward(20)
painter.seth(90)
painter.forward(80)
painter.seth(225)
painter.forward(10)
painter.seth(270)
painter.forward(70)
painter.setheading(225)
painter.forward(20)
painter.goto(0,48)
painter.end_fill()
painter.begin_fill()
painter.pendown()
painter.setheading(135)
painter.forward(20)
painter.seth(90)
painter.forward(80)
painter.seth(315)
painter.forward(10)
painter.seth(270)
painter.forward(70)
painter.setheading(316)
painter.forward(20)
painter.end_fill()
painter.up()
painter.goto(0,0)
painter.seth(270)
painter.down()
painter.forward(100)
painter.end_poly()
p = painter.get_poly()




wn.register_shape("spear",p)


#create planet
painter.goto(0,0)
painter.setheading (180)
painter.color (100,0,20)
painter.begin_fill()
#add turtles around edge of circle
for segment in range(int(360/turtle_distance)):
    new_turtle = trtl.Turtle(shape="spear")
    new_turtle.color(255,25,0)
    new_turtle.speed(0)
    new_turtle.turtlesize(1)
    painter.circle (600, turtle_distance)
    new_turtle_x = painter.xcor()
    new_turtle_y = painter.ycor()
    new_turtle_head = painter.heading()
    new_turtle.up()
    new_turtle.goto (new_turtle_x ,new_turtle_y )
    new_turtle.down()
    new_turtle.seth (new_turtle_head)
    detection_turtles.append(new_turtle)
   
painter.end_fill()
painter.goto(-100,-100)
#wn.tracer(0)
#configure cross values
painter.pencolor(100,255,170)
start_x=-600
start_y= -600
cross_height = 50
end_x = 600
amount = 20
#draw crosses
while (painter.ycor() < 0):
    original_x = start_x
    original_y = start_y
    step = 0
    painter.up()
    painter.goto (start_x,start_y)
    while (painter.xcor() < end_x):
        #create cross values 
        rand_x = random.randint(5,15)
        rand_y = random.randint (0,10)
        rand_size = random.randint(10,30)
        cross_height = rand_size
        collision = False
        red_cross = False
        painter.up()
        painter.goto (start_x,start_y)
        painter.down()


        #find cross distance
        if (painter.distance(0,-600) > 600):
            collision = True
        if (painter.distance(0,300) > 360 and painter.distance(0,300)<400):
            red_cross = True
       #does not draw if cross outside circle
        if(red_cross):
            painter.pencolor(255,0,0)
        else:
            painter.pencolor(100,255,170)
        if (collision):
            print("")
        else:
            painter.up()
            painter.setheading (90)
            painter.down()
            painter.forward(cross_height)
            painter.up()
            painter.goto (start_x-(cross_height/4),start_y+ cross_height/1.5)
            painter.down()
            painter.setheading (0)
            painter.forward(cross_height/2)
        print(red_cross)
       

        #change starting values for next cross
        start_x = start_x + rand_x
        start_y = original_y + rand_y
        step = step + 1
       
    start_y = original_y + 20
    start_x = original_x
wn.update()
wn.tracer(1)
wn.update()


#configure wings
painter.speed(0)
painter.up()
painter.pencolor(255,63,0)
painter.setheading (180)
degree = 10
wing_width = 9
wing_height = 10
wing_x = -30
wing_count = 0
wing_length = 10
change_x = 5




#draw wings
for l in range (2):
    wing_count = 0
    wing_width = 9
    wing_height = 10
    #itterate to mirror wings
    if (l == 1):
        wing_length = -10
        painter.seth (180)
        degree = -10
        change_x = -change_x
        wing_x = 30
    #draw one side of wings
    while (wing_count < 6):  
        painter.goto(wing_x,wing_height)
        painter.down()
        heading = (painter.heading())
        #tapers wing width
        for wing in range (3):
            painter.width(wing_width)
            painter.circle(600,wing_length)
            wing_width = wing_width - 2
        #sets values for next wing
        painter.setheading (heading - degree)
        wing_height = wing_height + 5
        wing_x = wing_x + change_x
        painter.up()
        wing_count = wing_count + 1
        wing_width = 9 - wing_count



while True:
   
    for new_turtle in detection_turtles:
   
        new_turtle.circle(600,5)
       


wn.mainloop ()





