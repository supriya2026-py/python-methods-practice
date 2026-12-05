sentance = input("enter a sentance: ")
words = sentance.split()
count_dict = {}

for w in words:
    if w in count_dict:
        count_dict[w] += 1
    else:
        count_dict[w] = 1

print(count_dict)