import numpy as np


# arr = np.array([1,2,3,4])


# print(arr)

# square = np.array([25,30])

# print(np.sqrt(square))
# print(np.sum(square))

# yash = np.array(["yash","suraj","parth"])

# print(yash)

#2d arrya

# twod = np.array([[1,2,3],[4,5,6],[7,8,9]])

# print(twod.size)

# ran = np.arange(2,11,2)

# print(ran)

# index = np.array(["yash","suraj","parth","mahesh","lund","virat","motu"])

# print(index[1:3])

# a = np.array([7,8,9,2])
# b = np.array([4,7,7,7])

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a*2)

# ages = np.array([20,18,22,30,55,60,17])

# print(np.max(ages))
# print(np.mean(ages))
# print(np.sum(ages))
# print(np.min(ages))

# numbers = np.arange(1,21)
# print(numbers)
# print(numbers[0:5])
# print(numbers[-5:])
# print(numbers[::-1])

#Reshaping Arrays

# ar = np.array([1,2,3,4,5,6])
# print(ar)

# mat = ar.reshape(3,2)
# print(mat)

# demo = np.arange(1,13)
# print(demo)

# matt = demo.reshape(3,4)
# print(matt)

#flatten

# hen = np.array([[1,2,3],
#                 [4,5,6]])
# print(hen.flatten())

#3. Boolean Filtering

# marks = np.array([77,83,22,99,86,21,55,88,93,46])
# print(marks[marks>80])

#Broadcasting

# b = [2,3,4,5]
# print(b*3)

# c = np.array([2,3,4,5])
# print(c*3)


#5. Random Numbers
# k = np.random.rand(1,101,5)

# print(k)

# 6. Matrix Multiplication

r = np.array([[1,2],[3,4]])

q = np.array([[5,6],[7,8]])
print(r@q)