fruits = [] 
# f1 = input("Enter name of first fruit: ")
# f2 = input("Enter name of second fruit: ")
# f3 = input("Enter name of third fruit: ")
# f4 = input("Enter name of fourth fruit: ")
# f5 = input("Enter name of fifth fruit: ")
# f6 = input("Enter name of sixth fruit: ")
# f7 = input("Enter name of seventh fruit: ")

# fruits = [f1, f2, f3, f4, f5, f6, f7]
# print("List of fruits:", fruits)

marks = []
# m1 = int(input("Enter marks for student 1: "))
# m2 = int(input("Enter marks for student 2: "))
# m3 = int(input("Enter marks for student 3: "))
# m4 = int(input("Enter marks for student 4: "))
# m5 = int(input("Enter marks for student 5: "))
# m6 = int(input("Enter marks for student 6: "))

# marks = [m1, m2, m3, m4, m5, m6]
# print("List of marks:", marks)
marks.sort()
print("Sorted marks:", marks)

# question 3 - tuple immutable
a = (12, 34, "kanha")
# a[2]="radha"  # This will cause an error since tuples are immutable
print("Original tuple:", a)
print("Type:", type(a))

# question 4 - sum a list of numbers
l = [1, 2, 3, 4, 5]
print("Sum of list:", sum(l))

# question 5 - count zeros in a tuple
t = (7, 0, 8, 0, 9, 9, 0, 9)
print("Number of zeros:", t.count(0))
print("Number of 9s:", t.count(9))