# set vs dictionary
# In Python, a set is an unordered collection of unique elements.
# A dictionary is a collection of key-value pairs.

s={1,4,5,3,33,90}
print("Set:", s) 

d={} # empty dictionary 

# big question in interview , what is the difference between set and dictionary?
# Answer: Set contains only values, Dictionary contains key-value pairs

# creating sets
set1 = {1, 2, 3, 4, 5, "haryy", "Kanha", "Neel"}
set2 = set([4, 5, 6, 7, 8])
print("Set 1:", set1)
print("Set 2:", set2)

#create empty set
empty_set = set()

#methods- no repetition, unindexed and unordered
set2.add(9)

print("union operation:", set1.union(set2))
print("intersection operation:", set1.intersection (set2))

print("length of elements in Set 1:", len(set1))

#print unique elements from both sets
print("Unique elements from both sets:", len(set1 | set2))

# demonstrate set operations
print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)
print("Symmetric Difference:", set1 ^ set2)

