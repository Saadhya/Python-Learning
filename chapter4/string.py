name='harry'
b="kanha"
c='''radha'''

# count start from 0 in starting and start from -1 when counting from last
print(name)
print(b)
print(c)

# indexing
ashort= name[0:2] # means it will print from 0 to 2 excluding index 2= ha
print(ashort)

# negative slicing
ashort= name[-1] # means it will print from last
print(ashort)
print("negative slicing: "+name[-4:-1])
print("positive string slicing: " +name[1:4])

print(name[:4]) # means it will print from start(0) to 4 excluding index 4
print(name[2:]) # means it will print from 2 to end
print(name[2:5]) # means it will print from 2 to 5 excluding index 5
