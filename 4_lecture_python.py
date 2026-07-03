string = ("Hussain bilal")
print(type(string.split()))

print("******************************************")

list1 = ["M", "na", "i", "Kh"]
list2 = ["y", "me", "s", "an"]

print(list(zip(list1,list2)))

add_list = [i+j for i,j in list(zip(list1,list2))]
print(add_list)

print("******************************************")

list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].append(7000)
print(list1)

print("******************************************")

candy_list = ['Jelly Belly','Kit Kat','Double Bubble','Milky Way','Three Musketeers']
no_of_items = [10,20,34,74,32]

for i in range(len(candy_list)):
  print(candy_list[i],"-",no_of_items[i])
print("******************************************")

list1 = [1,2,3,4,5,6]

for i in range(1,len(list1)):
    list1[i] = list1[i-1] + list1[i]

print(list1)
    
print("******************************************")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = [num for row in matrix for num in row]

print(result)

print("******************************************")
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
result = [list(row) for row in zip(*matrix)]

print(result)
print("******************************************")

list_1 = [[i + j*3 for i in range(3)] for j in range(3)]
print(list_1)

print("******************************************")

matrix = [[1,2,3],[4,5,6],[7,8,9]]

result = [max(row) for row in matrix]

print(result)
print("******************************************")

list_2d = [[1,2],
           [3,4]]

for row in list_2d:
    print(row)


print("******************************************")
