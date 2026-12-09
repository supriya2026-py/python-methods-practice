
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