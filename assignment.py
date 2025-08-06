my_list = list() #Creating an empty list

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

my_list.insert(1, 15)  # Inserting 15 at index 1

my_list.extend([50, 60, 70])  # Extending the list with multiple values

my_list.pop()  # Removing the last element (70)

my_list.sort()  # Sorting the list in ascending order

print(my_list.index(30))  # Finding the index of the value 30