# 1. Remove duplicates from a set
s = {1, 3, 4, 3}
print("Set after removing duplicates:", s)

# 2. Count unique words in a sentence
s = "welcome to python welcome"
l = []
for i in s.split():
    if i not in l:
        l.append(i)
print("Number of unique words:", len(l))

# 3. Find common elements of two sets
s = {1, 2, 3}
s2 = {5, 6, 3}
print("Common elements:", s & s2)

# 4. Find vowels present in a string
s = "hello"
l = []
for i in s:
    if i not in l and (i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u'):
        l.append(i)
print("Vowels:", l)

# 5. Check whether all characters are unique
s = input("Enter a string: ")
if len(s) == len(set(s)):
    print("All characters are unique")
else:
    print("Characters are not unique")

# 6. Find missing number from 1 to n
n = int(input("Enter n: "))
li = list(map(int, input("Enter numbers: ").split()))
for i in range(1, n + 1):
    if i not in li:
        print("Missing number:", i)

# 7. Find the first repeated element
li = [1, 2, 3, 4, 2, 5, 3]
seen = set()
for i in li:
    if i in seen:
        print("First repeated element:", i)
        break
    else:
        seen.add(i)

# 8. Check whether a string is a pangram
s = input("Enter a string: ")
alphabet = set("abcdefghijklmnopqrstuvwxyz")
if alphabet.issubset(set(s.lower())):
    print("Pangram")
else:
    print("Not a Pangram")