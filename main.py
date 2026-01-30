import random
import time
number = random.randint(0, 1000)

score = 0
rounds = 1
total_rounds = 10
t_time = 10
s_time = time.time()

while True:
    print("round", rounds/total_rounds*10)
    now = time.time()
    if now - s_time >= t_time:
        rounds += 1
        t_time -= 10
        print("Time's up!")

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
        t_time -= 10
        s_time = time.time()

    number = random.randint(0, 10)
