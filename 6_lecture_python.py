list_1 = [1,2,3,3,3,3,4,5]

def uniq_list(l):
    list_2 = []
    for i in l:
        if i not in list_2:
            list_2.append(i)
        else:
            continue
    
    return list_2
    
x = uniq_list([1,2,3,4,3,2,4,3,5,3,6,5])
print(x)
print("**************************************************************************")

def sort_hyphen_words(s):
    words = s.split('-')      # Split string into a list
    words.sort()              # Sort alphabetically
    return '-'.join(words)    # Join back with hyphens

# Input
s = input()

# Output
print(sort_hyphen_words(s))
print("**************************************************************************")

Sample_String = 'CampusX is an Online Mentorship Program fOr EnginEering studentS..'

def string_func(s):
    upp = 0
    low = 0
    for i in Sample_String.strip():
        if i.isupper():
            upp += 1
        elif i.islower():
            low += 1

    return upp, low

x = string_func(Sample_String)
print(x)
print("**************************************************************************")

L = [1, 2, 3, 4, 5, 6, 7, 8, 9]

result = list(map(lambda x: x if x % 2 == 0 else None, L))

# None values remove karna
result = [i for i in result if i is not None]

print(result)

print("**************************************************************************")
def is_perfect(n):
    total = 0

    for i in range(1, n):
        if n % i == 0:
            total += i

    return total == n


num = int(input("Enter a number: "))

if is_perfect(num):
    print("Perfect Number")
else:
    print("Not a Perfect Number")

print("**************************************************************************")

def concat_dict(*args):
    result = {}

    for d in args:
        result.update(d)

    return result


dic1 = {1:10, 2:20}
dic2 = {3:30, 4:40}
dic3 = {5:50, 6:60}

print(concat_dict(dic1, dic2, dic3))

print("**************************************************************************")

def max_occurrence_word(s):
    words = s.split()

    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    max_word = ""
    max_count = 0

    for key, value in freq.items():
        if value > max_count:
            max_count = value
            max_word = key

    return max_word, max_count


s = "hello how are you i am fine  you thank you hello"

word, count = max_occurrence_word(s)

print(word, "->", count)

print("**************************************************************************")


def max_occurrence_word(s):
    words = s.split()

    max_word = words[0]
    max_count = words.count(words[0])

    for word in words:
        if words.count(word) > max_count:
            max_count = words.count(word)
            max_word = word

    return max_word, max_count


print(max_occurrence_word("hello how are you i am fine thank you hello"))

print("**************************************************************************")


def max_occurrence_words(s):
    words = s.split()

    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    max_count = max(freq.values())

    for key, value in freq.items():
        if value == max_count:
            print(key, "->", value)


s = "ali ahmed ali ahmed usman hello how are you you i am fine thank you hello"
max_occurrence_words(s)