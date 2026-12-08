with open("data.txt", "a+") as f:
        f.seek(0)
        text = f.read()
        if not text:
                f.write("priya like python priya like coding")
                text = "priya like python priya like coding"
words = text.lower().split()
count = {}
for word in words:
        count[word] = count.get(word, 0) + 1
        for word in count:
               print(word, "->", count[word])

# count

def counter():
    count = 0
    def increase():
        nonlocal count
        count = count +1
        print(count)

    return increase

c1 = counter()
c1()
c1()
c1()

c2 = counter()
c2()