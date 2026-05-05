# M01: Remove all occurrences of 2
a = [1, 2, 4, 2, 5, 2, 6]
b = []
for i in range(len(a)):
    if a[i] != 2:
        b.append(a[i])
print(b)


# M02: Second largest distinct value
nums = [9, 2, 11, 7, 11, 3]
largest = nums[0]
for i in range(len(nums)):
    if nums[i] > largest:
        largest = nums[i]
second = None
for i in range(len(nums)):
    if nums[i] != largest:
        if second is None or nums[i] > second:
            second = nums[i]
print(second)


# M03: Rotate left by 1
a = [10, 20, 30, 40, 50]
first = a[0]
for i in range(len(a) - 1):
    a[i] = a[i + 1]
a[len(a) - 1] = first
print(a)


# M04: Insert 99 at index k
a = [1, 2, 3, 4, 5]
k = int(input())
a.append(0)
for i in range(len(a) - 1, k, -1):
    a[i] = a[i - 1]
a[k] = 99
print(a)


# M05: Delete element at index k
a = [5, 6, 7, 8, 9, 10]
k = int(input())
for i in range(k, len(a) - 1):
    a[i] = a[i + 1]
a.pop()
print(a)


# M06: Longest word
line = input()
word = ""
longest = ""
for i in range(len(line)):
    if line[i] != " ":
        word = word + line[i]
    else:
        if len(word) > len(longest):
            longest = word
        word = ""
if len(word) > len(longest):
    longest = word
print(longest)
print(len(longest))


# M07: Join words with separator
s = input()
result = ""
for i in range(len(s)):
    if s[i] == " ":
        result = result + " \\ "
    else:
        result = result + s[i]
print(result)


# M08: Unique elements (preserve order)
a = [3, 3, 2, 3, 1, 2, 4, 4]
u = []
for i in range(len(a)):
    found = False
    for j in range(len(u)):
        if a[i] == u[j]:
            found = True
    if found == False:
        u.append(a[i])
print(u)


# M09: Frequency count (no dictionary)
a = [1, 1, 1, 2, 2, 3, 4, 4]
seen = []
for i in range(len(a)):
    done = False
    for s in range(len(seen)):
        if a[i] == seen[s]:
            done = True
    if done == False:
        count = 0
        for j in range(len(a)):
            if a[j] == a[i]:
                count += 1
        print(a[i], "->", count)
        seen.append(a[i])


# M10: Bubble Sort
a = [8, 3, 5, 2, 9, 1]
n = len(a)
for i in range(n):
    for j in range(0, n - 1):
        if a[j] > a[j + 1]:
            temp = a[j]
            a[j] = a[j + 1]
            a[j + 1] = temp
print(a)