# Create a Python list containing the names of 10 different fruits
# Use the append() method to add two more fruits to the list
# Utilize the sort() method to sort the list in alphabetical order
# Employ the reverse() method to reverse the sorted list
# Use list slicing to extract the first 5 elements of the reversed list and store them in a new list
# Apply the index() method to find the position of a specific fruit in the original list
# Submit a Python script that includes all the above steps, along with print statements to verify the results of each operation
# Step 1: Create a list of 10 different fruits
fruits = ["Apple", "Banana", "Cherry", "Mango", "Orange", 
          "Grapes", "Pineapple", "Strawberry", "Watermelon", "Kiwi"]
print("Original list of fruits:", fruits)

# Step 2: Use append() to add two more fruits
fruits.append("Papaya")
fruits.append("Guava")
print("After appending two fruits:", fruits)

# Step 3: Sort the list alphabetically
fruits.sort()
print("Sorted list:", fruits)

# Step 4: Reverse the sorted list
fruits.reverse()
print("Reversed sorted list:", fruits)

# Step 5: Use slicing to extract the first 5 elements
top_5_fruits = fruits[:5]
print("First 5 fruits from reversed list:", top_5_fruits)

# Step 6: Use index() to find the position of a specific fruit
fruit_to_find = "Mango"
position = fruits.index(fruit_to_find)
print(f"Position of {fruit_to_find} in the list:", position)

