secret = 7
guess = int(input("guess a number 1 to 10: "))
if guess == secret:
    print("you win! ")
else:
    print("wrong! secret was", secret)