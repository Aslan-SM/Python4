# Task 1
nums = list(map(int, input().strip('[]').split(',')))
first = float('-inf')
second = float('-inf')
for x in nums:
    if x > first:
        if first != float('-inf') and x != first:
            second = first
        first = x
    elif first > x > second:
        second = x
if second == float('-inf'):
    print("No second largest")
else:
    print(second)

# Task 2
L = [1, 2, 3, 4, 5]
print([L[-1]] + L[:-1])

# Task 3
nums = list(map(int, input().strip('[]').split(',')))
evens = []
odds = []
for x in nums:
    if x % 2 == 0:
        evens.append(x)
    else:
        odds.append(x)
print(evens)
print(odds)

# Task 4
L = [[1, 2], [3, 4], [5]]
flat = []
for sub in L:
    for x in sub:
        flat.append(x)
print(flat)

# Task 5
t = (1, 2, 2, 3, 2, 4)
count = 0
for x in t:
    if x == 2:
        count += 1
print(count)

# Task 6
t = (1, 2, 3)
lst = []
for x in t:
    lst.append(x)
lst.append(4)
t = ()
for x in lst:
    t += (x,)
print(t)

# Task 7
t = (10, 20, 30)
a = t[0]
b = t[1]
c = t[2]
print(a, b, c)

# Task 8
t = ((1, 5), (2, 3), (7, 1))
best = t[0]
for x in t:
    if x[0] + x[1] > best[0] + best[1]:
        best = x
print(best)

# Task 9
nums = list(map(int, input().split()))
unique = []
for x in nums:
    if x not in unique:
        unique.append(x)
print(unique)

# Task 10
A = {1, 2}
B = {1, 2, 3, 4}
is_subset = True
for x in A:
    if x not in B:
        is_subset = False
        break
print(is_subset)

# Task 11
A = {1, 2, 3}
B = {3, 4, 5}
result = set()
for x in A:
    if x not in B:
        result.add(x)
for x in B:
    if x not in A:
        result.add(x)
print(result)

# Task 12
s = "programming"
unique = []
for ch in s:
    if ch not in unique:
        unique.append(ch)
print("".join(unique))

# Task 13
L = [2, 7, 11, 15]
target = 9
found = None
for i in range(len(L)):
    for j in range(i + 1, len(L)):
        if L[i] + L[j] == target:
            found = (L[i], L[j])
            break
    if found:
        break
print(found)

# Task 14
L = [1, 2, 2, 3, 4, 4, 5]
result = []
for x in L:
    count = 0
    for y in L:
        if x == y:
            count += 1
    if count == 1:
        result.append(x)
print(result)

# Task 15
L1 = [1, 2, 3, 4]
L2 = [2, 3, 5]
L3 = [2, 3, 6]
common = []
for x in L1:
    if x in L2 and x in L3:
        common.append(x)
print(common)