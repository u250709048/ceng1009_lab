# def fizz_buzz(n):
#     for num in range(1,n+1):
#         if num % 15 == 0:
#             print('FizzBuzz')
#         elif num % 5 == 0:
#             print('Buzz')
#         elif num % 3 == 0:
#             print('Fizz')
#
#         else:
#             print(num)
# print(fizz_buzz(16))



# def digit_sum(n):
#     sum=0
#     while n>0:
#         digit=n%10
#         sum=sum+digit
#         n=n//10
#     return sum
#
# print(digit_sum(1234))





# def alternate_case(s):
#     result = ''
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result += s[i].lower()
#
#         else:
#             result += s[i].upper()
#     return result
#
# print(alternate_case('Hello World'))



# import turtle
# def draw_polygon(t,sides,length):
#     angle = 360/sides
#     for i in range(sides):
#         t.forward(length)
#         t.left(angle)
#
# screen=turtle.Screen()
# t=turtle.Turtle()
# t.pensize(3)
#
# colors=["red","yellow","blue"]
# xPositions=[-150,-30,90]
# for i in range(3):
#     t.penup()
#     t.goto(xPositions[i],-30)
#     t.pendown()
#     t.pencolor(colors[i])
#     draw_polygon(t,i+3,60)
#
# screen.exitonclick()



# import turtle
#
# def filled_square(t,size,color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range (4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
#
# screen = turtle.Screen()
# t=turtle.Turtle()
#
# t.penup()
# t.goto(-165,-25)
#
# for i in range(5):
#     if i % 2==0:
#         color="red"
#
#     else:
#         color="blue"
#
#     t.pendown()
#     filled_square(t,50,color)
#     t.penup()
#     t.forward(70)
#
# screen.exitonclick()

.



# import turtle
# def draw_square(t,size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# screen = turtle.Screen()
# t=turtle.Turtle()
# t.pensize(2)
#
# for i in range(12):
#     draw_square(t,80)
#     t.left(360/12)
#
# screen.exitonclick()





# import turtle
# def draw_board(t,size,is_filled):
#     t.pencolor("black")
#     if is_filled:
#         t.fillcolor("black")
#         t.begin_fill()
#
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
#
#     if is_filled:
#         t.end_fill()
#
# screen = turtle.Screen()
# t = turtle.Turtle()
# t.speed(0)
#
#
# startX=-120
# startY=-120
# size=40



