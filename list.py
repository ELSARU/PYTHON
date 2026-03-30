"""
LIST:
   -list
   sets
   tuple
   dictionary"""

fruits = ["mangoes", "oranges", "bananas",2,3,4]
output = fruits [1]
output = fruits [2]

students = ["Jonh", "Roone", "Lopes", "Martha" , "Gillian"]
for student in students:
   print(student)

for index, student in enumerate(students):
   print(f"{index+1}.{student}")


students = ["Jonh", "Roone", "Lopes", "Martha" , "Gillian"]
students[0] = "Parker"
name = "Pete"
students[3] = "Maria"
output = students
# name[0] = "R"

colors = ["green","green", "green",  "blue", "blue","gray","purple","yellow"]
output = colors.count("green") # check how many times has "green" been repeated


my_list = [10, 20, 30, 40, 50, ]

total = sum(my_list)
average = total / len(my_list)
 
output =total
output =average


2. Reverse a list
Given: list1 = [100, 200, 300, 400, 500]

3. Write a function that takes a list with duplicate elements and returns a new list with only unique elements.
Given: list_with_duplicates = [1, 2, 2, 3, 1, 4, 5, 4]
Expected Output:[1, 2, 3, 4, 5]

"""

"""
1. Calculate and print the sum and average of all numbers in a list.
Given:
my_list = [10, 20, 30, 40, 50] 
"""
my_list = [10, 20, 30, 40, 50]
total = sum(my_list)
average = total/len(my_list)

"""
2. Reverse a list
Given: list1 = [100, 200, 300, 400, 500]
"""
list1 = [100, 200, 300, 400, 500]
list1.reverse()

"""
Write a function that takes a list with duplicate elements and returns a new list with only unique elements.
Given: list_with_duplicates = [1, 2, 2, 3, 1, 4, 5, 4]
Expected Output:[1, 2, 3, 4, 5] 
"""
list_with_duplicates = [1, 2, 2, 3, 1, 4, 5, 4]

list_without_duplicates = set(list_with_duplicates)

# print("--------------------------")
# print(f"AVG: {average}")
# print(f"SUM: {total}")
# print(f"reversed list: {list1}")
# print(f"list_without_duplicates: {list_without_duplicates}")
# print("--------------------------")


"""
 Calculate and print the sum and average of all numbers in a list.
Given:
my_list = [10, 20, 30, 40, 50]
total = sum(my_list)





























































print ("=====================")
print(output)
print ("=====================")