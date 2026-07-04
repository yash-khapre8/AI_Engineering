#excercise -1

# name = "Yash"
# age = 20
# college = "ITM "
# branch = "B-tech CSE"


# print(f"Hello my name is {name} my age is {age} and my college is {college} in that i have the branch os {branch}")

# excersice -2

# name = input("what is ur name ")
# age =  int(input("what is ur age"))
# city = input("which is ur city ")

# print(f"welcome {name} you are {age} year old, ur are from {city}")
# print(type(age))

#Day ---2

#Exercise 1

# a = int(input("number 1- "))
# b= int(input("number 2- "))

# print(f"sum {a + b}")
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a//b)

# user_age = int(input("enter ur age bro"))

# if (user_age>=18):
#     print("You are eligible to vote.")
# else :
#     print("You are not eligible to vote.")

# marks = int(input("enter ur marks bro"))

# if (marks>=90):
#     print("A")
# elif (marks>=75 and marks<=89):
#     print("B")
# elif (marks>=50 and marks<=74):
#     print("c")
# else: print("failed")

# Exercise 1

# Print numbers from 1 to 100.


# for i in range(2,101,2):
#     print(i)

# num = int(input("enter num "))
# for i in range (1,11):
#     print(i*num)

# square = int(input("square"))

# def num(square):
#     print(f"square is {square*square}")

# num(square)

#1. Lists (⭐ Most Important)

# cricket = ["virat", "rohit", "hardik"]

# cricket[1]="jaspreet"

# cricket.insert(1, "shami")

# cricket.append("sky")
# # # cricket.remove("shami")
# # cricket.pop(0)
# print(len(cricket))

# for i in range(1):
#     print(cricket)

# print(cricket[0:3])
# print(cricket[::-1])

# print(cricket[2::-1])

# print("boom" in cricket)

#2 tuples

# colour = ("red", "pink","brown", "yellow")

# # colour[0]= "black"

# print(colour)

#3  dictornies

# student = {
#     "name" : "Yash",
#     "Age" : 20,
#     "City" : "mimbai"

# }

# student["branch"]="cse"
# print(student.values())

# 4 set

# numbers = {1,2,3,2,4,6,9,4,1,9,7,99}

# print(numbers)

# file handing - day5

# file = open("data.txt", "r")

# # file.write("chutiya yash")

# print(file.read())

# file.close()

# Error handing 

try:
    num = int(input("enter an number ::"))
    print(num)
except Exception as e:
    print("plz dear enter a valid number")
    

# try:
#     a=20
#     b=0
#     print( a/b )
# except Exception as e:
#     print("dear you can't divide it buy zero")
