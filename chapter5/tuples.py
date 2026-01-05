# tuples are immutable

a = (1, 2, 3, 4, 5, 2, 4, 5, 3, 2)
print(a)
print(type(a))
# a[1]= 6 # this will throw an error
print(a.count(2)) #couting occurrences of 2
print(a.index(3)) #returning index of first occurrence of 3

#concatenation
b= (11, 33, 56, 47,99)
print(a+b)

#repeatition
print(b*2)

#slicing = creating new tuple from existing tuple as subset
print(a[1:4])

# sorting
print(sorted(a))

#membership
print(3 in a)
print(57 in b)

print(f"length of tuple is {len(a)}")

#reversing = creating new tuple from existing tuple as subset
# explanation = [::-1] means start from end and go to start with step -1 
print(f"reversed tuple is {b[::-1]}")

# unpacking
a, b, c, d, e = b
print(f"a={a}, b={b}, c={c}, d={d}, e={e}")