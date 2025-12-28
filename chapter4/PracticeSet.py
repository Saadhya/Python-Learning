# strings are immutable in python

# 1st question
# a = input("Enter your name: ")
# print("Good Afternoon, " + a)
# print(f"Good Afternoon, {a}")

# 2nd question
letter = '''Dear <|name|>,
You are selected!
<|date|>'''
# replace() chaining
print(letter.replace("<|name|>", "kanha").replace("<|date|>", "28-12-2025"))

# 3rd question
b= " hello  mike  "
print(b.find("  ")) # find() returns the index of the first occurrence of the specified value
# -1 is for not finding any index for the specified value

# 4th question
print(b.replace("  ", " "))
print(b.strip())

# 5th question
harryletter= "Dear harry,This python course is nice! Thanks!"
print(harryletter.replace("ry,", "ry,\n\t").replace("ce! ", "ce!\n"))


