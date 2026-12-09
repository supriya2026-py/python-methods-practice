# check if a word is in file



with open("read files/notes.txt", "r") as f:
     data = f.read()
     if "Python" in data:
        print("Yes, Python is there!")
     else:
        print("No")