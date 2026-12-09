# count lines, words, characters

with open("data.txt", "r") as f:
    data = f.read()                       #hello this is my first file
    print("lines:", data.count("\n") + 1)  #/n = 0, so 0 + 1 =1
    print("words:", len(data.split()))     #spliting by space ['hello','this','is','my','first','file,] len = 6
    print("chars:", len(data))             #count chars = 35
