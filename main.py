

h = 19
print(type(h))
print(h)

nume = "TEO"
print(nume[1:2])

user = input("User : ")
password = input("Password: ")

print("parola ta este " + "*" * len(password))

list = [1, 2, '3', True]
print(list[1:])

list.append(110)
list.insert(2, "haha")
print(list)

numberList = [1, 4, 6, 57, 3, 9, 7, 44]
numberList.sort()
newList =  sorted([1,8,3,6,4,5])
print(newList)

matrix = [[2,29,88], [3,7,4]]

my_tuple = ("apple", "banana", "orange")
print(my_tuple[1])

lista = [1, 2, 3, 4, 5, 6]
a, b, c, *d = lista

set1 = {1, 4, 3, 2, 1}
print(set1)

my_dict = {"nume" : "Robert", "varsta" : 21, "nota": False}
dict = {(1,2,3): 64, 'JHS': 8}

print(dict)

print(dict['JHS'])


