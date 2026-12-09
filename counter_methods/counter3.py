from collections import Counter
numbers = [1, 2, 1, 3, 1, 3]
c = Counter(numbers)
print(c.most_common(1))
print(c.most_common(2))