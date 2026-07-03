test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)]

result = {}

for tup in test_list:
    key = tup[0]

    if key not in result:
        result[key] = [key]

    result[key].append(tup[1])

final_result = [tuple(values) for values in result.values()]

print(final_result)
print("************************************************")

t = (1, 5, 7, 8, 10)
result = []
for i in range(len(t)):
    if i == 0:  # first element
        result.append(t[i] * t[i+1])
        
    elif i == len(t)-1:  # last element
        result.append(t[i] * t[i-1])
        
    else:  # middle elements
        result.append(t[i]*t[i-1] + t[i]*t[i+1])

print(tuple(result))

print("************************************************")


students = []

n = int(input("Enter No of records: "))

for i in range(n):
    print(f"\nEnter Details of student-{i+1}")

    name = input("Enter Student name: ")
    education = input("Enter Higher Education: ")
    skill = input("Enter Primary Skill: ")
    graduation = input("Enter Year of Graduation: ")

    students.append((name, education, skill, graduation))

print("\nEnter Job Role Requirement")

req_skill = input("Enter Skill: ")
req_education = input("Enter Higher Education: ")
req_graduation = input("Enter Year of Graduation: ")

found = False

for student in students:
    if (student[1] == req_education and
        student[2] == req_skill and
        student[3] == req_graduation):
        
        print(student)
        found = True

if not found:
    print("No such candidate")

print("************************************************")

list1 = [{'hi', 'bye'},{'Geeks', 'forGeeks'},('a', 'b'),['hi', 'bye'],['a', 'b']]

lists = 0
tuples = 0
sets = 0

for i in list1:
    # print(i)
    if type(i) == list:
        lists += 1
    elif type(i) == tuple:
        tuples += 1
    elif type(i) == set:
        sets += 1

print(lists)
print(tuples)
print(sets)

print("************************************************")

test_dict = {
    "CampusX": [5, 7, 9, 4, 0],
    "is": [6, 7, 4, 3, 3],
    "Best": [9, 9, 6, 5, 5]
}

max_count = 0
result = ""

for key in test_dict:
    unique_count = len(set(test_dict[key]))

    if unique_count > max_count:
        max_count = unique_count
        result = key

print(result)

print("************************************************")
test_str = 'CampusX best for DS students.'
repl_dict = {
    "best": "is the best channel",
    "DS": "Data-Science"
}

words = test_str.split()

result = []

for word in words:
    # last word students. کے آخر میں dot ہے
    if word in repl_dict:
        result.append(repl_dict[word])
    else:
        result.append(word)

print(" ".join(result))
print("************************************************")

test_list = ["DataScience", 3, "is", 8]
key_list = ["name", "id"]
result = []
for i in range(0, len(test_list), 2):
    d = dict(zip(key_list, test_list[i:i+2]))
    result.append(d)

print(result)

print("************************************************")

L = [
    ("akash", 10),
    ("gaurav", 12),
    ("anand", 14),
    ("suraj", 20),
    ("akhil", 25),
    ("ashish", 30)
]

result = {}

for key, value in L:
    print(key)
    # result[key] = [value]

print(result)
 