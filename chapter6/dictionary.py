marks = {
    "physics": 85,
    "chemistry": 90,
    "math": 95,
    90:"biology "
}

print(marks.items()) # Returns key-value pairs as tuples  
print("Physics:", marks["physics"])
print()  # Empty line for readability
print()
print("Keys:", marks.keys())  # Returns all keys
print("Values:", marks.values())  # Returns all values

# to update a value
marks["physics"] = 88
print("Updated physics mark:", marks["physics"])

# to add a new key-value pair
marks["biology"] = 92
print("Added biology mark:", marks["biology"])

# update and addition together
marks.update({"chemistry": 91, "english": 87}) # updates existing keys and adds new ones
print("Updated marks:", marks)
 
print("english marks:", marks.get("engliksh")) # it will return None
print("english marks:", marks.get("englisfh", "Not found")) # Key not found showing error directly
print("eng marks: ",marks["englishk"]) #it will throw error as list key doesn't exist
print("total subjects:", len(marks))