fruits = ["apple", "banana", "orange"]
print(fruits)

# add an element
fruits.append("mango")
print(fruits)

# change an element
fruits[1] = "banana"   # note: already "banana" — see below
print(fruits)

# delete the element at index 2
del fruits[2]

# display the output as a list
for index in fruits:
    print("\n", index)