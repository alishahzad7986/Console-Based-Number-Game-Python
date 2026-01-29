import random
number = random.randint(0, 1000)

score = 0
rounds = 1
total_rounds = 10

while True:

    if rounds > total_rounds:
        print("score", score)
        print("rounds", rounds-1)
        break


    num = int(input("Enter a number: "))


    if num > number:
        print("Your number is greater")
        continue

    elif num < number:
        print("Your number is less")
        continue

    else:
        print("Congrats! You win")
        score += 1
        rounds += 1

    number = random.randint(0, 1000)
