friends = ["saadhya", "kanha", "rohit", 23, True, "male"]
print(friends)
print(friends[1])
friends[0] = "kanuda" #unlike strings, lists are mutable

print(friends[0:4])

# on string after applying function there won't be any change in the original string
# while on list applying function will change the original list
friends.append("female")
print(friends)

l1 = [34,5,43,23,88,667,45,23,21,65,90]
l1.sort()
print(l1) 
l1.reverse()
print(l1)
print(f"length of list is {len(l1)}")
print(f"max of list is {max(l1)}")
print(f"min of list is {min(l1)}")
l1.remove(23)
print(f"after removing 23 {l1}")

# poping from end of the list
l1.pop()
print(f"after pop {l1}")

# poping from any index
l1.pop(2)
print(f"after poping from index 2 {l1}")

# inserting at any index
l1.insert(2, 24)
print(f"after inserting 24 at index 2 {l1}")