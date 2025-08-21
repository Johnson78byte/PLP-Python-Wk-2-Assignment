# create a list and append elements to it
my_list = []

my_list.append(10)
my_list.append(20)  
my_list.append(30)
my_list.append(40)
print(my_list)

# insert an element at a second position in a list.
my_list.insert(1, 15) 
print(my_list) 

 # extend the list with multiple elements.
my_list.extend([50, 60, 70])
print(my_list)

# remove the last element from the list.
my_list.pop(-1)
print(my_list) 

# sort the list in ascending order.
my_list.sort()
print(my_list)

# printing the index of the value 30
print(my_list[3])
