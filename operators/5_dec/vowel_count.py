word = input("enter a word: ")
vowels = "aeiouAEIOU"
count = 0
for ch in word:
    if ch in vowels:
        count += 1
        print("vowels:", count)