
# Question 1
# create a list
my_list = []

# Question 2
# append elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# print the list
print(my_list)
# Output the list
my_list
# Output: [10, 20, 30, 40]

# Question 3
my_list.insert(1, 15)
# print the modified list
print(my_list)
# Output the modified list
my_list
# Output: [10, 15, 20, 30, 40]

# Question 4
# extend the list with another list
my_list.extend([50, 60, 70])
# print the extended list
print(my_list)
# Output the extended list
my_list
# Output: [10, 15, 20, 30, 40, 50, 60, 70]

# Question 5    
# remove the last element from the my_list

my_list.pop()
# print the list after removing the last element    
print(my_list)
# Output the list after removing the last element   
my_list
# Output: [10, 15, 20, 30, 40, 50, 60]

# Question 6
# sort the list
my_list.sort()
# print the sorted list
print(my_list)
# Output the sorted list
my_list
# Output: [10, 15, 20, 30, 40, 50, 60]

# Question 7
# print the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print(index_of_30)
# Output the index of the value 30
index_of_30
# Output: 3
